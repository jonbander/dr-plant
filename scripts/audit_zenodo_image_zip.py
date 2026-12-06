#!/usr/bin/env python3
"""Download and audit a licensed image ZIP without extracting or committing images."""
from __future__ import annotations
import argparse, csv, hashlib, json, math, time, urllib.error, urllib.request, zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
import numpy as np
from PIL import Image, ImageFile

IMAGE_EXTS={".jpg",".jpeg",".png",".webp",".bmp",".tif",".tiff"}
MAX_ARCHIVE_BYTES=1_500_000_000
MAX_UNCOMPRESSED_BYTES=12_000_000_000
MAX_MEMBERS=100_000
MAX_MEMBER_BYTES=50_000_000

def download(url: str, target: Path, expected_bytes: int, expected_md5: str, chunk_size: int = 16 * 1024 * 1024, max_retries: int = 5) -> dict:
    """Download with HTTP Range chunks to avoid Zenodo/API gateway timeouts on large files."""
    if expected_bytes <= 0 or expected_bytes > MAX_ARCHIVE_BYTES:
        raise ValueError(f"Archive size outside configured safety limit: {expected_bytes}")
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    target.parent.mkdir(parents=True,exist_ok=True)
    md5=hashlib.md5(); sha=hashlib.sha256(); total=0
    with target.open("wb") as out:
        for start in range(0,expected_bytes,chunk_size):
            end=min(start+chunk_size-1,expected_bytes-1)
            expected_chunk=end-start+1
            last_error=None
            for attempt in range(max_retries):
                request=urllib.request.Request(url,headers={
                    "User-Agent":"DrPlant-Research-Audit/1.0",
                    "Range":f"bytes={start}-{end}",
                    "Accept-Encoding":"identity"
                })
                try:
                    with urllib.request.urlopen(request,timeout=90) as response:
                        status=getattr(response,"status",response.getcode())
                        if status!=206:
                            raise ValueError(f"Range request returned HTTP {status}, expected 206")
                        content_range=response.headers.get("Content-Range","")
                        expected_prefix=f"bytes {start}-{end}/{expected_bytes}"
                        if content_range.strip()!=expected_prefix:
                            raise ValueError(f"Content-Range mismatch: {content_range!r} != {expected_prefix!r}")
                        declared=response.headers.get("Content-Length")
                        if declared and int(declared)!=expected_chunk:
                            raise ValueError(f"Chunk Content-Length mismatch: {declared} != {expected_chunk}")
                        data=response.read()
                        if len(data)!=expected_chunk:
                            raise ValueError(f"Range body length {len(data)} != expected {expected_chunk}")
                    md5.update(data); sha.update(data); out.write(data); total+=len(data)
                    last_error=None
                    break
                except urllib.error.HTTPError as exc:
                    last_error=exc
                    if exc.code not in (408,429,500,502,503,504) or attempt==max_retries-1:
                        raise
                except (urllib.error.URLError,TimeoutError,ConnectionError) as exc:
                    last_error=exc
                    if attempt==max_retries-1:
                        raise
                time.sleep(min(2 ** attempt,20))
            if last_error is not None:
                raise last_error
            if total>MAX_ARCHIVE_BYTES:
                raise ValueError("Archive exceeds configured safety limit")
    if total!=expected_bytes:
        raise ValueError(f"Downloaded byte count {total} != expected {expected_bytes}")
    if md5.hexdigest().lower()!=expected_md5.lower():
        target.unlink(missing_ok=True)
        raise ValueError(f"Publisher MD5 mismatch: {md5.hexdigest()}")
    return {"bytes":total,"md5":md5.hexdigest(),"sha256":sha.hexdigest(),"publisher_md5_verified":True,"download_method":"http-range-chunks","chunk_size":chunk_size}

def phash(image: Image.Image) -> str:
    image= image.convert("L").resize((32,32),Image.Resampling.LANCZOS)
    pixels=np.asarray(image,dtype=np.float32)
    n=32
    x=np.arange(n); k=np.arange(n)[:,None]
    dct=np.cos((math.pi/n)*(x+0.5)*k)
    dct[0,:]*=math.sqrt(1/n); dct[1:,:]*=math.sqrt(2/n)
    coeff=dct @ pixels @ dct.T
    low=coeff[:8,:8].flatten()
    median=float(np.median(low[1:]))
    bits=low>median
    value=0
    for bit in bits: value=(value<<1)|int(bit)
    return f"{value:016x}"

def hamming(a: str,b: str) -> int:
    return (int(a,16)^int(b,16)).bit_count()

def inventory(zip_path: Path, out_dir: Path, expected_images: int|None=None) -> dict:
    ImageFile.LOAD_TRUNCATED_IMAGES=False
    out_dir.mkdir(parents=True,exist_ok=True)
    image_rows=[]; other_rows=[]; top=Counter(); second=Counter(); extensions=Counter()
    unreadable=[]; symlinks=[]; phashes=[]
    with zipfile.ZipFile(zip_path) as zf:
        infos=[i for i in zf.infolist() if not i.is_dir()]
        if len(infos)>MAX_MEMBERS: raise ValueError(f"Archive has too many members: {len(infos)}")
        total_uncompressed=sum(i.file_size for i in infos)
        if total_uncompressed>MAX_UNCOMPRESSED_BYTES: raise ValueError(f"Uncompressed size exceeds safety limit: {total_uncompressed}")
        for info in infos:
            path=PurePosixPath(info.filename)
            if path.is_absolute() or ".." in path.parts: raise ValueError(f"Unsafe ZIP path: {info.filename}")
            if info.file_size>MAX_MEMBER_BYTES: raise ValueError(f"Suspiciously large ZIP member: {info.filename}")
            mode=(info.external_attr>>16)&0o170000
            if mode==0o120000:
                symlinks.append(info.filename); continue
            parts=path.parts
            if parts: top[parts[0]]+=1
            if len(parts)>1: second[parts[1]]+=1
            ext=path.suffix.lower(); extensions[ext or "[no extension]"]+=1
            row={"archive_path":info.filename,"uncompressed_bytes":info.file_size,"compressed_bytes":info.compress_size,"crc32":f"{info.CRC:08x}","extension":ext}
            if ext not in IMAGE_EXTS:
                other_rows.append(row); continue
            digest=hashlib.sha256(); image_bytes=bytearray()
            # Images are capped at 50 MB; buffer only one image at a time for safe decode.
            with zf.open(info,"r") as src:
                while True:
                    chunk=src.read(1024*1024)
                    if not chunk: break
                    digest.update(chunk); image_bytes.extend(chunk)
            try:
                import io
                with Image.open(io.BytesIO(image_bytes)) as im:
                    im.verify()
                with Image.open(io.BytesIO(image_bytes)) as im:
                    width,height=im.size; perceptual=phash(im)
                status="ok"
            except Exception as exc:
                width=height=None; perceptual=""; status=f"unreadable:{type(exc).__name__}"; unreadable.append(info.filename)
            row.update({"sha256":digest.hexdigest(),"width":width,"height":height,"phash64":perceptual,"decode_status":status})
            image_rows.append(row)
            if perceptual: phashes.append((info.filename,perceptual))
    # Compare pHash candidates, then reopen only those pairs for exact-byte/pixel review.
    near=[]
    for i,(name_a,hash_a) in enumerate(phashes):
        for name_b,hash_b in phashes[i+1:]:
            dist=hamming(hash_a,hash_b)
            if dist<=4: near.append({"image_a":name_a,"image_b":name_b,"phash_hamming":dist})
    import io
    from PIL import ImageChops, ImageDraw
    review_rows=[]; panels=[]
    with zipfile.ZipFile(zip_path) as zf:
        for pair in near:
            raw_a=zf.read(pair["image_a"]); raw_b=zf.read(pair["image_b"])
            im_a=Image.open(io.BytesIO(raw_a)).convert("RGB")
            im_b=Image.open(io.BytesIO(raw_b)).convert("RGB")
            pixel_identical=im_a.size==im_b.size and ImageChops.difference(im_a,im_b).getbbox() is None
            arr_a=np.asarray(im_a.resize((256,256)),dtype=np.int16)
            arr_b=np.asarray(im_b.resize((256,256)),dtype=np.int16)
            mean_abs=float(np.abs(arr_a-arr_b).mean())
            row={**pair,"class_a":PurePosixPath(pair["image_a"]).parts[-2],"class_b":PurePosixPath(pair["image_b"]).parts[-2],
                 "file_bytes_identical":hashlib.sha256(raw_a).digest()==hashlib.sha256(raw_b).digest(),
                 "pixel_identical":pixel_identical,"mean_absolute_pixel_difference_256":round(mean_abs,4),
                 "sha256_a":hashlib.sha256(raw_a).hexdigest(),"sha256_b":hashlib.sha256(raw_b).hexdigest()}
            review_rows.append(row)
            thumb_a=im_a.copy(); thumb_a.thumbnail((300,300))
            thumb_b=im_b.copy(); thumb_b.thumbnail((300,300))
            panel=Image.new("RGB",(640,370),"white")
            panel.paste(thumb_a,((320-thumb_a.width)//2,35))
            panel.paste(thumb_b,(320+(320-thumb_b.width)//2,35))
            draw=ImageDraw.Draw(panel)
            draw.text((8,8),f'{row["class_a"]}: {PurePosixPath(pair["image_a"]).name}',fill="black")
            draw.text((328,8),f'{row["class_b"]}: {PurePosixPath(pair["image_b"]).name}',fill="black")
            draw.text((8,345),f'pHash distance={pair["phash_hamming"]}; pixel_identical={pixel_identical}; MAE={mean_abs:.3f}',fill="black")
            panels.append(panel)
    if panels:
        columns=2; rows_count=(len(panels)+columns-1)//columns
        sheet=Image.new("RGB",(columns*640,rows_count*370),(235,235,235))
        for idx,panel in enumerate(panels): sheet.paste(panel,((idx%columns)*640,(idx//columns)*370))
        sheet.save(out_dir/"near-duplicate-review-contact-sheet.jpg",quality=88)
    image_rows.sort(key=lambda x:x["archive_path"]); other_rows.sort(key=lambda x:x["archive_path"])
    outputs=[("image-manifest.csv",image_rows),("non-image-members.csv",other_rows),("near-duplicate-candidates.csv",review_rows)]
    for filename,rows in outputs:
        fields=list(rows[0]) if rows else (["image_a","image_b","phash_hamming"] if "near" in filename else ["archive_path"])
        with (out_dir/filename).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    report={"status":"archive_downloaded_and_integrity_audited_review_required","archive_file":zip_path.name,"image_count":len(image_rows),"expected_image_count":expected_images,"expected_count_matches":None if expected_images is None else len(image_rows)==expected_images,"non_image_member_count":len(other_rows),"uncompressed_total_bytes":total_uncompressed,"top_level_member_counts":dict(top),"second_level_member_counts":dict(second),"extension_counts":dict(extensions),"unreadable_images":unreadable,"symlink_members_skipped":symlinks,"near_duplicate_candidate_pairs_phash_hamming_le_4":len(near),"near_duplicate_candidate_file":"near-duplicate-candidates.csv","near_duplicate_contact_sheet":"near-duplicate-review-contact-sheet.jpg","cross_label_near_duplicate_pairs":sum(1 for p in review_rows if p["class_a"]!=p["class_b"]),"pixel_identical_pairs":sum(1 for p in review_rows if p["pixel_identical"]),"image_manifest":"image-manifest.csv","model_trained":False,"training_authorized":False,"notes":["No files were extracted to a filesystem tree; all members were read in-place from ZIP.","pHash candidates are review leads, not automatic duplicate deletions.","This run audits only this archive; cross-dataset deduplication still requires existing Dr.Plant manifests and Drive assets.","Do not set expert_confirmed from dataset labels alone; retain reported provenance until review."]}
    (out_dir/"archive-audit-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--url",required=True); p.add_argument("--expected-bytes",type=int,required=True); p.add_argument("--expected-md5",required=True)
    p.add_argument("--expected-images",type=int,default=5267); p.add_argument("--download-to",type=Path,default=Path("/tmp/grapevine.zip")); p.add_argument("--out",type=Path,default=Path("audit-output"))
    a=p.parse_args()
    integrity=download(a.url,a.download_to,a.expected_bytes,a.expected_md5)
    report=inventory(a.download_to,a.out,a.expected_images); report["archive_integrity"]=integrity
    (a.out/"archive-audit-report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps(report,ensure_ascii=False,indent=2))
if __name__=="__main__": main()

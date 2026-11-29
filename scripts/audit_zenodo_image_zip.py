#!/usr/bin/env python3
"""Download and audit a licensed image ZIP without extracting or committing images."""
from __future__ import annotations
import argparse, csv, hashlib, json, math, urllib.request, zipfile
from collections import Counter
from pathlib import Path, PurePosixPath
import numpy as np
from PIL import Image, ImageFile

IMAGE_EXTS={".jpg",".jpeg",".png",".webp",".bmp",".tif",".tiff"}
MAX_ARCHIVE_BYTES=1_500_000_000
MAX_UNCOMPRESSED_BYTES=12_000_000_000
MAX_MEMBERS=100_000
MAX_MEMBER_BYTES=50_000_000

def download(url: str, target: Path, expected_bytes: int, expected_md5: str) -> dict:
    target.parent.mkdir(parents=True,exist_ok=True)
    md5=hashlib.md5(); sha=hashlib.sha256(); total=0
    request=urllib.request.Request(url,headers={"User-Agent":"DrPlant-Research-Audit/1.0"})
    with urllib.request.urlopen(request,timeout=90) as response, target.open("wb") as out:
        declared=response.headers.get("Content-Length")
        if declared and int(declared)!=expected_bytes:
            raise ValueError(f"Content-Length mismatch: {declared} != {expected_bytes}")
        while True:
            chunk=response.read(1024*1024)
            if not chunk: break
            total+=len(chunk)
            if total>MAX_ARCHIVE_BYTES: raise ValueError("Archive exceeds configured safety limit")
            md5.update(chunk); sha.update(chunk); out.write(chunk)
    if total!=expected_bytes: raise ValueError(f"Downloaded byte count {total} != expected {expected_bytes}")
    if md5.hexdigest().lower()!=expected_md5.lower(): raise ValueError(f"Publisher MD5 mismatch: {md5.hexdigest()}")
    return {"bytes":total,"md5":md5.hexdigest(),"sha256":sha.hexdigest(),"publisher_md5_verified":True}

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
    # Compare only same-resolution pHash candidates; report Hamming distance <= 4.
    near=[]
    for i,(name_a,hash_a) in enumerate(phashes):
        for name_b,hash_b in phashes[i+1:]:
            dist=hamming(hash_a,hash_b)
            if dist<=4: near.append({"image_a":name_a,"image_b":name_b,"phash_hamming":dist})
    image_rows.sort(key=lambda x:x["archive_path"]); other_rows.sort(key=lambda x:x["archive_path"])
    for filename,rows in [("image-manifest.csv",image_rows),("non-image-members.csv",other_rows),("near-duplicate-candidates.csv",near)]:
        fields=list(rows[0]) if rows else (["image_a","image_b","phash_hamming"] if "near" in filename else ["archive_path"])
        with (out_dir/filename).open("w",newline="",encoding="utf-8") as f:
            w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)
    report={"status":"archive_downloaded_and_integrity_audited_review_required","archive_file":zip_path.name,"image_count":len(image_rows),"expected_image_count":expected_images,"expected_count_matches":None if expected_images is None else len(image_rows)==expected_images,"non_image_member_count":len(other_rows),"uncompressed_total_bytes":total_uncompressed,"top_level_member_counts":dict(top),"second_level_member_counts":dict(second),"extension_counts":dict(extensions),"unreadable_images":unreadable,"symlink_members_skipped":symlinks,"near_duplicate_candidate_pairs_phash_hamming_le_4":len(near),"near_duplicate_candidate_file":"near-duplicate-candidates.csv","image_manifest":"image-manifest.csv","model_trained":False,"training_authorized":False,"notes":["No files were extracted to a filesystem tree; all members were read in-place from ZIP.","pHash candidates are review leads, not automatic duplicate deletions.","This run audits only this archive; cross-dataset deduplication still requires existing Dr.Plant manifests and Drive assets.","Do not set expert_confirmed from dataset labels alone; retain reported provenance until review."]}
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

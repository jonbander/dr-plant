#!/usr/bin/env python3
"""Prepare a vine-stratified 150-300 image Dryad leaf-outline review batch.

Streams the 2.32 GB source archive, does not save the compressed archive, and
extracts only selected candidate images with verified SHA-256 hashes. This
creates no annotations and does not approve any mask as Gold.
"""
import argparse, csv, hashlib, json, random, re, tarfile, tempfile, shutil
from collections import defaultdict
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen

ARCHIVE_URL="https://datadryad.org/downloads/file_stream/314849"
KEY_URL="https://datadryad.org/downloads/file_stream/314848"
IMAGE_RE=re.compile(r"^([LK])(\d{2})(\d{2})[A-Z]?\.(?:jpg|jpeg)$",re.I)

def load_key(stream):
    reader=csv.DictReader(stream.read().decode("utf-8-sig").splitlines())
    required={"block","row","vine","cultivar","country"}
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        raise ValueError("Dryad key.csv has unexpected columns; refusing to infer vine identities.")
    groups=defaultdict(set)
    for row in reader:
        block=(row.get("block") or "").strip().upper()
        if block not in ("K","L"): continue
        try: r=int(row["row"]); v=int(row["vine"])
        except (TypeError,ValueError): continue
        gid=f"{block}{r:02d}{v:02d}"
        groups[gid].add(((row.get("cultivar") or "").strip(),(row.get("country") or "").strip()))
    result={}
    for gid,values in groups.items():
        cultivars={x[0] for x in values if x[0]};countries={x[1] for x in values if x[1]}
        result[gid]={"cultivar":next(iter(cultivars)) if len(cultivars)==1 else "UNRESOLVED",
                     "country":next(iter(countries)) if len(countries)==1 else "UNRESOLVED",
                     "key_status":"verified_exact_location" if len(cultivars)==1 and len(countries)==1 else "conflicting_key_rows"}
    return result

def choose_group_order(key,target,seed):
    by_cultivar=defaultdict(list)
    for gid,meta in key.items():
        if meta["key_status"]=="verified_exact_location" and meta["country"].upper()=="FRANCE": by_cultivar[meta["cultivar"]].append(gid)
    rng=random.Random(seed)
    for values in by_cultivar.values(): rng.shuffle(values)
    chosen=[]
    while True:
        progressed=False
        for cultivar in sorted(by_cultivar):
            if by_cultivar[cultivar]:
                chosen.append(by_cultivar[cultivar].pop());progressed=True
                if len(chosen)>=target: return chosen
        if not progressed: return chosen

def jpeg_dimensions(data):
    if len(data)<4 or data[:2]!=b"\xff\xd8": return (None,None)
    i=2
    while i<len(data)-9:
        if data[i]!=0xFF: i+=1;continue
        while i<len(data) and data[i]==0xFF: i+=1
        if i>=len(data): break
        marker=data[i];i+=1
        if marker in (0xD8,0xD9) or 0xD0<=marker<=0xD7: continue
        if i+2>len(data): break
        length=int.from_bytes(data[i:i+2],"big")
        if length<2 or i+length>len(data): break
        if marker in (0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF):
            height=int.from_bytes(data[i+3:i+5],"big");width=int.from_bytes(data[i+5:i+7],"big")
            return width,height
        i+=length
    return (None,None)

def prepare(archive_stream,key,outdir,target=150,seed=20261207):
    if not 150<=target<=300: raise ValueError("target must be between 150 and 300")
    group_order=choose_group_order(key,target,seed)
    if not group_order: raise ValueError("Dryad key has no verified vine groups")
    selected=set(group_order);outdir=Path(outdir);outdir.mkdir(parents=True,exist_ok=True)
    if any(outdir.iterdir()): raise ValueError("Output image directory must be empty; refusing to overwrite files")
    candidates=defaultdict(list); seen_names=set()
    with tempfile.TemporaryDirectory(prefix="drplant-goldmask-candidates-") as temp:
        temp=Path(temp)
        with tarfile.open(fileobj=archive_stream,mode="r|gz",bufsize=1024*1024) as tar:
            for member in tar:
                if not member.isfile(): continue
                name=PurePosixPath(member.name).name;m=IMAGE_RE.fullmatch(name)
                if not m: continue
                gid=m.group(1).upper()+m.group(2)+m.group(3)
                if gid not in selected: continue
                if name in seen_names: raise ValueError(f"Duplicate image basename in archive: {name}")
                source=tar.extractfile(member)
                if source is None: continue
                digest=hashlib.sha256();data=bytearray()
                while True:
                    chunk=source.read(1024*1024)
                    if not chunk: break
                    digest.update(chunk);data.extend(chunk)
                source.close()
                if not data: raise ValueError(f"Empty source image: {member.name}")
                width,height=jpeg_dimensions(data)
                if not width or not height: raise ValueError(f"Could not read JPEG dimensions: {member.name}")
                temp_name=f"{gid}_{len(candidates[gid])+1:03d}_{name}"
                temp_path=temp/temp_name;temp_path.write_bytes(data)
                candidates[gid].append({"filename":name,"relative_path":member.name.replace("\\\\","/"),
                    "sha256":digest.hexdigest(),"width":width,"height":height,"temp_path":str(temp_path)})
                seen_names.add(name)
        available=[g for g in group_order if candidates.get(g)]
        if len(available)<target and sum(len(v) for v in candidates.values())<target:
            raise RuntimeError(f"Only {sum(len(v) for v in candidates.values())} images from {len(available)} verified vine groups; cannot prepare {target} without inventing data.")
        chosen=[]
        # First include one image from every available vine group, then add a
        # second/third image per vine in round-robin order until target reached.
        for gid in available:
            chosen.append((gid,candidates[gid][0]))
        depth=1
        while len(chosen)<target:
            progressed=False
            for gid in available:
                if len(candidates[gid])>depth:
                    chosen.append((gid,candidates[gid][depth]));progressed=True
                    if len(chosen)==target: break
            if not progressed: break
            depth+=1
        if len(chosen)!=target: raise RuntimeError(f"Only {len(chosen)} candidate images available; target {target} not met.")
        rows=[]
        for idx,(gid,item) in enumerate(chosen,1):
            dest=outdir/item["filename"]
            if dest.exists(): raise ValueError(f"Refusing to overwrite {dest}")
            shutil.copyfile(item["temp_path"],dest)
            meta=key[gid]
            rows.append({"id":f"GM150-{idx:03d}","filename":item["filename"],
                "relative_path":item["relative_path"],"group_id":gid,"cultivar":meta["cultivar"],
                "country":meta["country"],"sha256":item["sha256"],"source_key_status":meta["key_status"],
                "source_key_url":KEY_URL,"auto_status":"not_annotated","mask_type":"leaf_mask",
                "width":item["width"],"height":item["height"],"annotation_status":"not_reviewed","reviewers":[]})
    return rows

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest-out",type=Path,required=True);p.add_argument("--target",type=int,default=150)
    p.add_argument("--seed",type=int,default=20261207);p.add_argument("--key-url",default=KEY_URL);p.add_argument("--key-file",type=Path,help="Optional archived French subset of the original Dryad key.csv");p.add_argument("--archive-url",default=ARCHIVE_URL)
    a=p.parse_args()
    if a.key_file:
        with a.key_file.open("rb") as r:key=load_key(r)
    else:
        with urlopen(Request(a.key_url,headers={"User-Agent":"DrPlant-GoldMask-Batch/1.0"}),timeout=90) as r:key=load_key(r)
    print("Verified Dryad French key groups:",len(key))
    print("Streaming original archive (~2.32 GB); compressed archive is not saved.")
    with urlopen(Request(a.archive_url,headers={"User-Agent":"DrPlant-GoldMask-Batch/1.0"}),timeout=120) as r:
        rows=prepare(r,key,a.out,a.target,a.seed)
    a.manifest_out.parent.mkdir(parents=True,exist_ok=True)
    a.manifest_out.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":"CANDIDATE_IMAGES_READY_FOR_ANNOTATION","images":len(rows),
      "unique_vine_groups":len({x["group_id"] for x in rows}),"sha256_verified":len(rows),
      "gold_masks_accepted":0,"manifest":str(a.manifest_out),"image_dir":str(a.out),
      "note":"No masks were created. Every image still needs two independent blinded reviews."},ensure_ascii=False,indent=2))
if __name__=="__main__":main()

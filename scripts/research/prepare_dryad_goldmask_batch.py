#!/usr/bin/env python3
"""Prepare a 150-image, vine-stratified Dryad leaf-outline review batch."""
import argparse, csv, hashlib, json, random, re, tarfile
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
        cultivars={x[0] for x in values if x[0]}; countries={x[1] for x in values if x[1]}
        result[gid]={"cultivar":next(iter(cultivars)) if len(cultivars)==1 else "UNRESOLVED",
                     "country":next(iter(countries)) if len(countries)==1 else "UNRESOLVED",
                     "key_status":"verified_exact_location" if len(cultivars)==1 and len(countries)==1 else "conflicting_key_rows"}
    return result
def choose_groups(key,target,seed):
    by_cultivar=defaultdict(list)
    for gid,meta in key.items():
        if meta["key_status"]=="verified_exact_location": by_cultivar[meta["cultivar"]].append(gid)
    rng=random.Random(seed)
    for values in by_cultivar.values(): rng.shuffle(values)
    chosen=[]
    while len(chosen)<target:
        progressed=False
        for cultivar in sorted(by_cultivar):
            if by_cultivar[cultivar]:
                chosen.append(by_cultivar[cultivar].pop());progressed=True
                if len(chosen)==target: break
        if not progressed: break
    if len(chosen)<target:
        raise ValueError(f"Only {len(chosen)} verified vine groups available; {target} required. Do not duplicate vines to pad the sample.")
    return set(chosen)
def prepare(archive_stream,key,outdir,target=150,seed=20261207):
    if not 150<=target<=300: raise ValueError("target must be between 150 and 300")
    selected=choose_groups(key,target,seed);outdir=Path(outdir);outdir.mkdir(parents=True,exist_ok=True)
    seen=set();rows=[]
    with tarfile.open(fileobj=archive_stream,mode="r|gz",bufsize=1024*1024) as tar:
        for member in tar:
            if not member.isfile(): continue
            name=PurePosixPath(member.name).name;m=IMAGE_RE.fullmatch(name)
            if not m: continue
            gid=m.group(1).upper()+m.group(2)+m.group(3)
            if gid not in selected or gid in seen: continue
            source=tar.extractfile(member)
            if source is None: continue
            digest=hashlib.sha256();data=bytearray()
            while True:
                chunk=source.read(1024*1024)
                if not chunk: break
                digest.update(chunk);data.extend(chunk)
            source.close()
            if not data: raise ValueError(f"Empty source image: {member.name}")
            if any(r["filename"]==name for r in rows): raise ValueError(f"Duplicate basename: {name}")
            (outdir/name).write_bytes(data);meta=key[gid]
            rows.append({"id":f"GM150-{len(rows)+1:03d}","filename":name,
              "relative_path":member.name.replace("\\","/"),"group_id":gid,
              "cultivar":meta["cultivar"],"country":meta["country"],"sha256":digest.hexdigest(),
              "source_key_status":meta["key_status"],"source_key_url":KEY_URL,
              "auto_status":"not_annotated","mask_type":"leaf_mask","width":None,"height":None,
              "annotation_status":"not_reviewed","reviewers":[]})
            seen.add(gid);print(f"Prepared {len(rows)}/{target}: {gid} {name}")
            if len(rows)==target: break
    if len(rows)!=target: raise RuntimeError(f"Archive supplied only {len(rows)} of {target} selected vine groups.")
    return rows
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path,required=True)
    p.add_argument("--manifest-out",type=Path,required=True);p.add_argument("--target",type=int,default=150)
    p.add_argument("--seed",type=int,default=20261207);p.add_argument("--key-url",default=KEY_URL);p.add_argument("--archive-url",default=ARCHIVE_URL)
    a=p.parse_args()
    with urlopen(Request(a.key_url,headers={"User-Agent":"DrPlant-GoldMask-Batch/1.0"}),timeout=90) as r:key=load_key(r)
    print("Verified Dryad key groups:",len(key))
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

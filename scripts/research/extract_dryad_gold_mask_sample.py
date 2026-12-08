#!/usr/bin/env python3
"""Stream the public Dryad archive and extract only the 24 approved Gold Mask images.

The 2.32 GB archive is never saved to disk. Only the selected images are written,
and each image must match the SHA-256 recorded in sample-manifest.json.
"""
import argparse, hashlib, json, os, tarfile
from pathlib import Path, PurePosixPath
from urllib.request import Request, urlopen
from dryad_auth import dryad_headers

DEFAULT_ARCHIVE_URL="https://datadryad.org/api/v2/files/314849/download"

def _parts(value):
    return tuple(p for p in PurePosixPath(str(value).replace("\\","/")).parts if p not in (".",""))

def extract_selected(archive_stream, manifest_rows, output_dir):
    targets={}
    for row in manifest_rows:
        rel=_parts(row["relative_path"])
        filename=str(row["filename"])
        if not rel or PurePosixPath(filename).name!=filename or rel[-1]!=filename:
            raise ValueError(f"Unsafe or inconsistent manifest path: {row.get('relative_path')}")
        if rel in targets:
            raise ValueError(f"Duplicate manifest path: {row['relative_path']}")
        targets[rel]=row
    output_dir=Path(output_dir);output_dir.mkdir(parents=True,exist_ok=True)
    found=set()
    with tarfile.open(fileobj=archive_stream,mode="r|gz",bufsize=1024*1024) as archive:
        for member in archive:
            if not member.isfile():
                continue
            parts=_parts(member.name)
            matches=[(rel,row) for rel,row in targets.items() if len(parts)>=len(rel) and parts[-len(rel):]==rel]
            if not matches:
                continue
            if len(matches)!=1:
                raise ValueError(f"Ambiguous archive member path: {member.name}")
            rel,row=matches[0]
            key=row["id"]
            if key in found:
                raise ValueError(f"Duplicate archive image for sample {key}: {member.name}")
            source=archive.extractfile(member)
            if source is None:
                raise ValueError(f"Could not read archive member: {member.name}")
            destination=output_dir/row["filename"]
            temporary=destination.with_suffix(destination.suffix+".part")
            digest=hashlib.sha256();written=0
            try:
                with temporary.open("wb") as out:
                    while True:
                        chunk=source.read(1024*1024)
                        if not chunk: break
                        out.write(chunk);digest.update(chunk);written+=len(chunk)
                expected=str(row["sha256"]).lower()
                actual=digest.hexdigest()
                if actual!=expected:
                    temporary.unlink(missing_ok=True)
                    raise ValueError(f"SHA-256 mismatch for {key}/{row['filename']}: expected {expected}, got {actual}")
                if written==0:
                    temporary.unlink(missing_ok=True)
                    raise ValueError(f"Empty image extracted for {key}")
                os.replace(temporary,destination)
            finally:
                source.close()
                temporary.unlink(missing_ok=True)
            found.add(key)
            print(f"Verified {len(found)}/{len(targets)}: {row['filename']} ({written:,} bytes)")
            if len(found)==len(targets):
                break
    missing=sorted(set(row["id"] for row in manifest_rows)-found)
    if missing:
        raise RuntimeError("Archive ended before all target images were found: "+", ".join(missing))
    return [output_dir/row["filename"] for row in manifest_rows]

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest",type=Path,required=True)
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--archive-url",default=DEFAULT_ARCHIVE_URL)
    args=parser.parse_args()
    manifest=json.loads(args.manifest.read_text(encoding="utf-8"))
    if len(manifest)!=24:
        raise SystemExit(f"Expected the checked-in 24-image sample manifest, found {len(manifest)} records")
    request=Request(args.archive_url,headers=dryad_headers())
    print("Opening Dryad archive stream (about 2.32 GB); the archive will not be saved locally.")
    with urlopen(request,timeout=90) as response:
        total=response.headers.get("Content-Length")
        if total: print(f"Remote archive size: {int(total):,} bytes")
        paths=extract_selected(response,manifest,args.out)
    print(f"SUCCESS: extracted and SHA-256-verified {len(paths)} images into {args.out}")
if __name__=="__main__": main()

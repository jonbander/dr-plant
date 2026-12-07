#!/usr/bin/env python3
"""Build a local review.html whose embedded manifest matches an expanded image sample."""
import argparse, json, re
from pathlib import Path

def build(source_html, manifest_path, output_html):
    html=Path(source_html).read_text(encoding="utf-8")
    manifest=json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    if not isinstance(manifest,list) or not (150 <= len(manifest) <= 300):
        raise ValueError("Expanded Gold Mask review manifest must contain 150-300 image records.")
    ids=[x.get("id") for x in manifest]
    names=[x.get("filename") for x in manifest]
    hashes=[x.get("sha256","") for x in manifest]
    if len(set(ids))!=len(ids) or len(set(names))!=len(names):
        raise ValueError("Sample IDs and filenames must be unique.")
    if any(not re.fullmatch(r"[0-9a-f]{64}",str(h).lower()) for h in hashes):
        raise ValueError("Every selected image must have a verified SHA-256.")
    replacement="const MANIFEST="+json.dumps(manifest,ensure_ascii=False,separators=(",",":"))+";"
    html,n=re.subn(r"const MANIFEST=\[.*?\];",lambda _:replacement,html,count=1,flags=re.S)
    if n!=1: raise ValueError("Could not find exactly one embedded MANIFEST array in source review.html.")
    html=html.replace("اختر الصور الـ24 كلها","اختر جميع الصور المحددة في manifest ("+str(len(manifest))+" صورة)")
    html=html.replace("الصور الـ24","الصور المحددة ("+str(len(manifest))+" صورة)")
    Path(output_html).write_text(html,encoding="utf-8")
    return {"status":"READY_FOR_HUMAN_ANNOTATION","images":len(manifest),"output":str(output_html),
            "gold_masks_accepted":0,"note":"Generating the review page does not create annotations or approve any mask."}
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source-html",required=True,type=Path)
    p.add_argument("--manifest",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    a=p.parse_args();print(json.dumps(build(a.source_html,a.manifest,a.out),ensure_ascii=False,indent=2))
if __name__=="__main__":main()

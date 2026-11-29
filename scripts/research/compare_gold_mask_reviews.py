#!/usr/bin/env python3
"""Compare two independent polygon reviews for the Dr.Plant Vitis leaf-mask sample.

This tool reports agreement only. It never resolves disagreements or marks masks
as Gold Masks automatically; a human must review conflicts and set task-specific
acceptance thresholds before a signed gate profile can use the audit.
"""
import argparse, json, math
from datetime import date
from pathlib import Path

def load_review(path):
    data=json.loads(path.read_text(encoding="utf-8"))
    if data.get("schema_version") != "drplant-gold-mask-review/1.0":
        raise ValueError(f"Unsupported review schema: {path}")
    reviewer=data.get("reviewer") or {}
    for key in ("id","role"):
        if not str(reviewer.get(key,"")).strip():
            raise ValueError(f"Reviewer {key} missing: {path}")
    records={}
    for row in data.get("records",[]):
        sid=row.get("sample_id")
        if not sid or sid in records:
            raise ValueError(f"Missing/duplicate sample_id in {path}: {sid}")
        records[sid]=row
    return data,reviewer,records

def rasterize(polygons,width,height):
    mask=bytearray(width*height)
    for polygon in polygons:
        if not isinstance(polygon,list) or len(polygon)<3:
            continue
        pts=[]
        for point in polygon:
            if not isinstance(point,list) or len(point)!=2:
                raise ValueError("Malformed polygon point")
            x,y=point
            if not (isinstance(x,(int,float)) and isinstance(y,(int,float)) and 0<=x<=1 and 0<=y<=1):
                raise ValueError("Polygon coordinates must be normalized to [0,1]")
            pts.append((x*width,y*height))
        minx=max(0,int(math.floor(min(p[0] for p in pts))))
        maxx=min(width-1,int(math.ceil(max(p[0] for p in pts))))
        miny=max(0,int(math.floor(min(p[1] for p in pts))))
        maxy=min(height-1,int(math.ceil(max(p[1] for p in pts))))
        for iy in range(miny,maxy+1):
            py=iy+0.5
            intersections=[]
            for i,(x1,y1) in enumerate(pts):
                x2,y2=pts[(i+1)%len(pts)]
                if (y1<=py<y2) or (y2<=py<y1):
                    intersections.append(x1+(py-y1)*(x2-x1)/(y2-y1))
            intersections.sort()
            for j in range(0,len(intersections)-1,2):
                left=max(minx,int(math.ceil(intersections[j]-0.5)))
                right=min(maxx,int(math.floor(intersections[j+1]-0.5)))
                if right>=left:
                    start=iy*width+left
                    mask[start:start+right-left+1]=b"\x01"*(right-left+1)
    return mask

def boundary(mask,width,height):
    out=bytearray(width*height)
    for y in range(height):
        for x in range(width):
            i=y*width+x
            if not mask[i]: continue
            if x==0 or x==width-1 or y==0 or y==height-1 or not (mask[i-1] and mask[i+1] and mask[i-width] and mask[i+width]):
                out[i]=1
    return out

def dilate(mask,width,height,radius=1):
    out=bytearray(width*height)
    for y in range(height):
        for x in range(width):
            if mask[y*width+x]:
                for yy in range(max(0,y-radius),min(height,y+radius+1)):
                    for xx in range(max(0,x-radius),min(width,x+radius+1)):
                        out[yy*width+xx]=1
    return out

def metrics(a,b,width,height):
    inter=sum(x and y for x,y in zip(a,b)); na=sum(a); nb=sum(b); union=na+nb-inter
    iou=inter/union if union else 1.0
    dice=(2*inter/(na+nb)) if na+nb else 1.0
    ba=boundary(a,width,height); bb=boundary(b,width,height)
    da=dilate(ba,width,height,1); db=dilate(bb,width,height,1)
    pa=sum(ba); pb=sum(bb)
    precision=sum(x and y for x,y in zip(ba,db))/pa if pa else (1.0 if not pb else 0.0)
    recall=sum(x and y for x,y in zip(bb,da))/pb if pb else (1.0 if not pa else 0.0)
    bf1=2*precision*recall/(precision+recall) if precision+recall else 0.0
    return {"iou":iou,"dice":dice,"boundary_f1":bf1}

def polygons_for(row):
    if row.get("review_decision") not in ("two_leaves","one_leaf"):
        return []
    polys=row.get("polygons") or {}
    done=row.get("polygon_finished") or {}
    result=[]
    for name in ("leaf1","leaf2"):
        p=polys.get(name) or []
        if len(p)>=3 and done.get(name) is True:
            result.append(p)
    return result

def compare(manifest_path,review_a_path,review_b_path,minimum_images=24):
    manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
    by_id={r["id"]:r for r in manifest}
    da,ra,aa=load_review(review_a_path); db,rb,bb=load_review(review_b_path)
    if ra["id"]==rb["id"]:
        raise ValueError("Two different reviewer IDs are required")
    if da.get("dataset",{}).get("doi")!="10.5061/dryad.g79cnp5mn" or db.get("dataset",{}).get("doi")!="10.5061/dryad.g79cnp5mn":
        raise ValueError("Review files do not identify the expected Dryad dataset")
    common=sorted(set(aa)&set(bb)&set(by_id))
    per=[]; conflicts=[]; skipped=[]
    for sid in common:
        a,b=aa[sid],bb[sid]; src=by_id[sid]
        for row in (a,b):
            if row.get("source_sha256")!=src["sha256"] or row.get("filename")!=src["filename"]:
                raise ValueError(f"Source image identity mismatch: {sid}")
        if a.get("review_decision")!=b.get("review_decision"):
            conflicts.append({"sample_id":sid,"kind":"decision_disagreement","reviewer_a":a.get("review_decision"),"reviewer_b":b.get("review_decision")})
            continue
        pa,pb=polygons_for(a),polygons_for(b)
        if not pa or not pb:
            skipped.append({"sample_id":sid,"reason":"no comparable completed leaf polygons","decision":a.get("review_decision")})
            continue
        ma=rasterize(pa,src["width"],src["height"]); mb=rasterize(pb,src["width"],src["height"])
        m=metrics(ma,mb,src["width"],src["height"])
        per.append({"sample_id":sid,"filename":src["filename"],"group_id":src["group_id"],**m})
        if m["iou"]<0.85 or m["dice"]<0.92 or m["boundary_f1"]<0.85:
            conflicts.append({"sample_id":sid,"kind":"mask_boundary_disagreement","metrics":m,"note":"Review threshold is a triage flag only; not a universal acceptance standard."})
    if len(common)!=len(by_id):
        missing=[sid for sid in by_id if sid not in aa or sid not in bb]
    else: missing=[]
    if not per:
        avg={"mean_pairwise_iou":0.0,"mean_pairwise_dice":0.0,"boundary_f1":0.0}
    else:
        avg={"mean_pairwise_iou":sum(x["iou"] for x in per)/len(per),
             "mean_pairwise_dice":sum(x["dice"] for x in per)/len(per),
             "boundary_f1":sum(x["boundary_f1"] for x in per)/len(per)}
    unresolved=len(conflicts)+len(skipped)+len(missing)
    report={
      "schema_version":"drplant-gold-mask-audit/1.0","status":"REVIEW_REQUIRED","mask_type":"leaf_mask",
      "dataset_doi":"10.5061/dryad.g79cnp5mn","reviewed_images":len(per),"double_reviewed_images":len(common),
      "minimum_images":minimum_images,"independent_reviewers":2,
      "reviewer_records":[
        {"reviewer_id":ra["id"],"reviewer_role":ra["role"],"review_date":str(da.get("created_at",""))[:10]},
        {"reviewer_id":rb["id"],"reviewer_role":rb["role"],"review_date":str(db.get("created_at",""))[:10]}],
      "agreement_metrics":avg,"acceptance_thresholds":{},
      "per_image_metrics":per,"conflicts":conflicts,"skipped":skipped,"missing_reviews":missing,
      "conflict_resolution":{"method":"","unresolved_cases":unresolved,"resolution_reference":None},
      "notes":["This report never resolves disagreements automatically.",
               "Thresholds must be justified and approved by the project reviewer before use.",
               "A reviewed polygon describes visible 2D leaf silhouette only; it is not a disease lesion mask.",
               "REVIEW_REQUIRED is intentional; this report is not eligible for Phase 0 training approval."]
    }
    if len(common)<minimum_images:
        report["notes"].append(f"Only {len(common)} images have double reviews; minimum required is {minimum_images}.")
    return report

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--review-a",type=Path,required=True)
    p.add_argument("--review-b",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--minimum-images",type=int,default=24)
    a=p.parse_args()
    result=compare(a.manifest,a.review_a,a.review_b,a.minimum_images)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"status":result["status"],"double_reviewed_images":result["double_reviewed_images"],
      "comparable_masks":result["reviewed_images"],"unresolved_cases":result["conflict_resolution"]["unresolved_cases"],
      "agreement_metrics":result["agreement_metrics"],"output":str(a.out)},ensure_ascii=False,indent=2))
if __name__=="__main__": main()

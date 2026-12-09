#!/usr/bin/env python3
"""Prepare unreviewed leaf-silhouette preannotations from the CC0 Dryad Vitis archive.
These are NOT Gold Masks until two independent human reviews and adjudication are recorded.
Requires numpy, scipy and Pillow.
"""
import argparse, csv, hashlib, json, os, random
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

def otsu(gray):
    hist=np.bincount(gray.ravel(),minlength=256).astype(np.float64)
    prob=hist/hist.sum(); omega=np.cumsum(prob); mu=np.cumsum(prob*np.arange(256)); mt=mu[-1]
    den=omega*(1-omega); score=np.zeros(256); ok=den>0
    score[ok]=(mt*omega[ok]-mu[ok])**2/den[ok]
    return int(np.argmax(score))

def make_mask(gray, threshold):
    raw=gray < threshold
    raw=ndimage.binary_closing(raw,structure=np.ones((5,5),dtype=bool),iterations=1)
    raw=ndimage.binary_opening(raw,structure=np.ones((3,3),dtype=bool),iterations=1)
    labels,n=ndimage.label(raw)
    counts=np.bincount(labels.ravel())
    min_area=max(5000,int(gray.size*0.005))
    keep=np.where(counts>=min_area)[0]; keep=keep[keep!=0]
    mask=np.isin(labels,keep)
    mask=ndimage.binary_fill_holes(mask)
    # Remove small isolated artifacts after hole filling.
    labels,n=ndimage.label(mask); counts=np.bincount(labels.ravel())
    keep=np.where(counts>=min_area)[0]; keep=keep[keep!=0]
    mask=np.isin(labels,keep)
    return mask, len(keep), [int(counts[i]) for i in keep]

def analyze(path, max_size=None):
    with Image.open(path) as im:
        rgb=im.convert('RGB')
        if max_size:
            rgb.thumbnail((max_size,max_size),Image.Resampling.LANCZOS)
        arr=np.asarray(rgb); gray=np.asarray(rgb.convert('L'))
    t=otsu(gray); mask,ncomp,areas=make_mask(gray,t)
    mlo,_,_=make_mask(gray,max(1,t-5)); mhi,_,_=make_mask(gray,min(254,t+5))
    inter=np.logical_and(mlo,mhi).sum(); union=np.logical_or(mlo,mhi).sum()
    stability=float(inter/union) if union else 0.0
    frac=float(mask.mean())
    edge=np.zeros(mask.shape,dtype=bool); edge[:3,:]=True;edge[-3:,:]=True;edge[:,:3]=True;edge[:,-3:]=True
    edge_pixels=int(np.logical_and(mask,edge).sum())
    edge_fraction=float(edge_pixels/max(1,mask.sum()))
    # Heuristic score only; not a correctness probability.
    area_score=max(0.0,1.0-abs(frac-0.24)/0.24)
    comp_score=1.0 if 1<=ncomp<=4 else max(0.0,1.0-0.15*(ncomp-4))
    edge_score=max(0.0,1.0-edge_fraction*12)
    score=0.45*stability+0.25*area_score+0.15*comp_score+0.15*edge_score
    return arr,mask,{'otsu_threshold':t,'foreground_fraction':frac,'component_count':ncomp,'component_areas':';'.join(map(str,sorted(areas,reverse=True))),
                     'stability_iou_tminus5_tplus5':stability,'edge_fraction':edge_fraction,'heuristic_quality_score':score}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--dataset-root',required=True)
    ap.add_argument('--source-manifest',required=True)
    ap.add_argument('--output-dir',required=True)
    ap.add_argument('--count',type=int,default=150)
    ap.add_argument('--country',default='FRANCE')
    args=ap.parse_args()
    root=Path(args.dataset_root); out=Path(args.output_dir); masks=out/'masks'; overlays=out/'overlays'; sheets=out/'review-sheets'
    for p in (masks,overlays,sheets):p.mkdir(parents=True,exist_ok=True)
    with open(args.source_manifest,newline='',encoding='utf-8-sig') as f: source=list(csv.DictReader(f))
    candidates=[r for r in source if r.get('country','').strip().upper()==args.country.upper() and r.get('key_match_count')=='1' and r.get('dvit')]
    # Cheap 512px preflight for all French images, then full-resolution masks only for selected rows.
    ranked=[]
    for r in candidates:
        p=root/r['folder']/r['filename']; _,_,metrics=analyze(p,max_size=512)
        group=f"{r['block']}-{int(r['row']):02d}-{int(r['vine']):02d}"
        ranked.append({**r,**metrics,'group_id':group})
    best_by_dvit={}
    for r in ranked:
        dvit=r['dvit']
        if dvit not in best_by_dvit or r['heuristic_quality_score']>best_by_dvit[dvit]['heuristic_quality_score']:
            best_by_dvit[dvit]=r
    selected=list(best_by_dvit.values())
    selected_groups={r['group_id'] for r in selected}
    if len(selected)<args.count:
        extras=sorted((r for r in ranked if r['group_id'] not in selected_groups),key=lambda x:x['heuristic_quality_score'],reverse=True)
        for r in extras:
            if r['group_id'] in selected_groups:continue
            selected.append(r);selected_groups.add(r['group_id'])
            if len(selected)>=args.count:break
    selected=sorted(selected[:args.count],key=lambda x:(x['folder'],x['dvit'],x['filename']))
    manifest=[]; sheet_images=[]
    for idx,r in enumerate(selected,1):
        p=root/r['folder']/r['filename']; arr,mask,metrics=analyze(p)
        r={**r,**metrics,'_mask':mask,'_image':arr}
        stem=f"dryad-fr-{idx:03d}-{r['filename'].rsplit('.',1)[0]}"
        mask_path=masks/(stem+'.png'); overlay_path=overlays/(stem+'.jpg')
        Image.fromarray((r['_mask']*255).astype(np.uint8),'L').save(mask_path,optimize=True)
        overlay=r['_image'].copy().astype(np.float32)
        overlay[r['_mask']]=overlay[r['_mask']]*0.42+np.array([0,220,80],dtype=np.float32)*0.58
        thumb=Image.fromarray(overlay.astype(np.uint8)).resize((240,180),Image.Resampling.LANCZOS)
        draw=ImageDraw.Draw(thumb);draw.rectangle((0,0,240,25),fill=(0,0,0));draw.text((4,5),f"{idx:03d} {r['cultivar'][:24]}",fill='white')
        thumb.save(overlay_path,quality=82,optimize=True)
        sheet_images.append((idx,thumb))
        manifest.append({'candidate_id':f'DRYAD-FR-{idx:03d}','source_image':f"{r['folder']}/{r['filename']}",'source_sha256':r['sha256'],
                         'folder':r['folder'],'filename':r['filename'],'dvit':r['dvit'],'total_dvit':r['total_dvit'],'cultivar':r['cultivar'],
                         'country':r['country'],'block':r['block'],'row':r['row'],'vine':r['vine'],'group_id':r['group_id'],
                         'mask_path':str(mask_path),'overlay_path':str(overlay_path),**{k:v for k,v in r.items() if k in ('otsu_threshold','foreground_fraction','component_count','component_areas','stability_iou_tminus5_tplus5','edge_fraction','heuristic_quality_score')},
                         'reviewer_1_status':'PENDING','reviewer_2_status':'PENDING','adjudication_status':'PENDING','gold_mask_status':'NOT_GOLD_PREANNOTATION_ONLY'})
    with open(out/'dryad-french-leafmask-candidate-manifest.csv','w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=list(manifest[0]),lineterminator='\n');w.writeheader();w.writerows(manifest)
    # Five-by-six contact sheets for compact human review.
    for start in range(0,len(sheet_images),30):
        batch=sheet_images[start:start+30]; sheet=Image.new('RGB',(240*5,180*6),(245,245,245))
        for j,(_,im) in enumerate(batch):sheet.paste(im,((j%5)*240,(j//5)*180))
        sheet.save(sheets/f'review-{start//30+1:02d}.jpg',quality=82,optimize=True)
    summary={'source':'Dryad Vitis vinifera leaf images, Zenodo mirror 5001792, CC0','french_images_available':len(candidates),
             'unique_dvit_in_french_candidates':len(best_by_dvit),'selected_candidates':len(manifest),
             'unique_vine_groups_selected':len({r['group_id'] for r in manifest}),
             'unique_dvit_selected':len({r['dvit'] for r in manifest}),
             'unique_cultivars_selected':len({r['cultivar'] for r in manifest}),
             'folder_counts':dict(__import__('collections').Counter(r['folder'] for r in manifest)),
             'mean_heuristic_quality_score':float(np.mean([r['heuristic_quality_score'] for r in manifest])),
             'mean_stability_iou':float(np.mean([r['stability_iou_tminus5_tplus5'] for r in manifest])),
             'mean_foreground_fraction':float(np.mean([r['foreground_fraction'] for r in manifest])),
             'review_status':'NO_HUMAN_REVIEW_COMPLETED','accepted_gold_masks':0,
             'important':'All masks are automatic Otsu preannotations. They are not Gold Masks and must not be used for training until two independent reviewers and adjudication confirm leaf boundaries.'}
    json.dump(summary,open(out/'dryad-french-leafmask-candidate-summary.json','w'),indent=2)
    print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
#!/usr/bin/env python3
"""Independent color-background segmentation check for Dryad Otsu leaf-mask candidates.
Agreement is algorithmic QC only; it is not human review or Gold Mask acceptance.
Requires numpy, scipy and Pillow.
"""
import argparse,csv,json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage

def otsu(x):
 h=np.bincount(x.ravel(),minlength=256).astype(np.float64);p=h/h.sum();o=np.cumsum(p);m=np.cumsum(p*np.arange(256));d=o*(1-o);s=np.zeros(256);ok=d>0;s[ok]=(m[-1]*o[ok]-m[ok])**2/d[ok];return int(np.argmax(s))
def clean(m):
 m=ndimage.binary_closing(m,structure=np.ones((5,5),dtype=bool),iterations=1)
 m=ndimage.binary_opening(m,structure=np.ones((3,3),dtype=bool),iterations=1)
 lab,n=ndimage.label(m);c=np.bincount(lab.ravel());ids=[i for i in range(1,len(c)) if c[i]>=max(5000,int(m.size*.005))]
 m=np.isin(lab,ids);return ndimage.binary_fill_holes(m)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--dataset-root',required=True);ap.add_argument('--candidate-dir',required=True);a=ap.parse_args()
 root=Path(a.dataset_root);out=Path(a.candidate_dir);m2dir=out/'masks-color-distance';ddir=out/'disagreement';sdir=out/'agreement-review-sheets'
 for p in (m2dir,ddir,sdir):p.mkdir(parents=True,exist_ok=True)
 manifest_path=out/'dryad-french-leafmask-candidate-manifest.csv'
 with open(manifest_path,newline='',encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
 ious=[];sheets=[]
 for r in rows:
  src=root/r['folder']/r['filename'];rgb=Image.open(src).convert('RGB');arr=np.asarray(rgb).astype(np.float32)
  gray=np.asarray(rgb.convert('L'));otsu_mask=clean(gray<otsu(gray))
  border=np.concatenate([arr[:30,:,:].reshape(-1,3),arr[-30:,:,:].reshape(-1,3),arr[:,:30,:].reshape(-1,3),arr[:,-30:,:].reshape(-1,3)])
  bg=np.median(border,axis=0);dist=np.sqrt(((arr-bg)**2).sum(2));dist8=np.clip(dist,0,255).astype(np.uint8)
  color_mask=clean(dist8>otsu(dist8))
  inter=np.logical_and(otsu_mask,color_mask).sum();union=np.logical_or(otsu_mask,color_mask).sum();iou=float(inter/union) if union else 0.0
  stem=Path(r['mask_path']).stem
  mp=m2dir/(stem+'.png');dp=ddir/(stem+'.png')
  Image.fromarray((color_mask*255).astype(np.uint8),'L').save(mp,optimize=True)
  Image.fromarray((np.logical_xor(otsu_mask,color_mask)*255).astype(np.uint8),'L').save(dp,optimize=True)
  r['color_distance_mask_path']=str(mp);r['algorithmic_agreement_iou']=f'{iou:.6f}';r['disagreement_mask_path']=str(dp)
  r['algorithmic_qc_status']='HIGH_AGREEMENT_NOT_HUMAN_REVIEWED' if iou>=0.95 else 'MANUAL_REVIEW_PRIORITY'
  ious.append(iou)
  overlay=arr.copy();overlay[otsu_mask]=overlay[otsu_mask]*0.42+np.array([0,220,80])*0.58
  diff=np.logical_xor(otsu_mask,color_mask);overlay[diff]=np.array([255,40,40])
  thumb=Image.fromarray(overlay.astype(np.uint8)).resize((240,180),Image.Resampling.LANCZOS)
  draw=ImageDraw.Draw(thumb);draw.rectangle((0,0,240,25),fill=(0,0,0));draw.text((4,5),f"{r['candidate_id']} IoU {iou:.3f}",fill='white')
  sheets.append(thumb)
 with open(manifest_path,'w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 for start in range(0,len(sheets),30):
  sheet=Image.new('RGB',(1200,1080),(245,245,245))
  for j,im in enumerate(sheets[start:start+30]):sheet.paste(im,((j%5)*240,(j//5)*180))
  sheet.save(sdir/f'agreement-{start//30+1:02d}.jpg',quality=82,optimize=True)
 summary=json.load(open(out/'dryad-french-leafmask-candidate-summary.json'))
 summary['independent_color_background_method']={'mean_iou_vs_gray_otsu':float(np.mean(ious)),'median_iou':float(np.median(ious)),'p10_iou':float(np.percentile(ious,10)),'minimum_iou':float(np.min(ious)),'count_iou_below_0_90':sum(x<0.90 for x in ious),'count_iou_below_0_95':sum(x<0.95 for x in ious),'method':'median border RGB background estimate + Otsu on color distance; same morphology cleanup','interpretation':'High algorithmic agreement supports mask stability but does not replace two independent human reviews or expert adjudication.'}
 json.dump(summary,open(out/'dryad-french-leafmask-candidate-summary.json','w'),indent=2)
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
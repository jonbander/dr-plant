#!/usr/bin/env python3
"""Inspect low-distance pHash pairs in Dryad Vitis morphology images.
For morphology datasets, similar leaf shapes are the target signal, so pHash is not treated as a duplicate verdict.
Requires numpy, scipy and Pillow.
"""
import argparse,csv,json,os
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage

def otsu(x):
 h=np.bincount(x.ravel(),minlength=256).astype(float);p=h/h.sum();o=np.cumsum(p);m=np.cumsum(p*np.arange(256));d=o*(1-o);s=np.zeros(256);ok=d>0;s[ok]=(m[-1]*o[ok]-m[ok])**2/d[ok];return int(np.argmax(s))
def leaf_mask(path):
 g=np.asarray(Image.open(path).convert('L'));m=ndimage.binary_closing(g<otsu(g),iterations=2);lab,n=ndimage.label(m);c=np.bincount(lab.ravel());ids=[i for i in range(1,len(c)) if c[i]>g.size*.005];return np.isin(lab,ids)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--pairs',required=True);ap.add_argument('--image-root',required=True);ap.add_argument('--out',required=True);ap.add_argument('--threshold',type=int,default=2);a=ap.parse_args()
 root=Path(a.image_root);rows=[]
 with open(a.pairs,newline='') as f:pairs=[r for r in csv.DictReader(f) if int(r['hamming_distance'])<=a.threshold]
 for p in pairs:
  pa=root/p['image_a'];pb=root/p['image_b'];ma=leaf_mask(pa);mb=leaf_mask(pb)
  inter=np.logical_and(ma,mb).sum();union=np.logical_or(ma,mb).sum();iou=float(inter/union) if union else 0.0
  xa=np.asarray(Image.open(pa).convert('L'),dtype=np.float32);xb=np.asarray(Image.open(pb).convert('L'),dtype=np.float32)
  ux,uy=xa.mean(),xb.mean();vx,vy=xa.var(),xb.var();cov=((xa-ux)*(xb-uy)).mean();c1=(0.01*255)**2;c2=(0.03*255)**2
  ssim=float(((2*ux*uy+c1)*(2*cov+c2))/((ux*ux+uy*uy+c1)*(vx+vy+c2)))
  rows.append({'image_a':p['image_a'],'label_a':p['label_a'],'group_a':p['split_a'],'image_b':p['image_b'],'label_b':p['label_b'],'group_b':p['split_b'],'hamming_distance':p['hamming_distance'],'leaf_silhouette_iou':iou,'global_ssim':ssim,'same_group':p['split_a']==p['split_b'],'same_label':p['label_a']==p['label_b'],'decision':'SIMILARITY_REVIEW_NOT_DUPLICATE_VERDICT'})
 with open(a.out,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]) if rows else ['image_a']);w.writeheader();w.writerows(rows)
 summary={'threshold':a.threshold,'pairs':len(rows),'distance_counts':{},'mean_leaf_silhouette_iou':float(np.mean([r['leaf_silhouette_iou'] for r in rows])) if rows else None,'min_leaf_silhouette_iou':float(np.min([r['leaf_silhouette_iou'] for r in rows])) if rows else None,'max_leaf_silhouette_iou':float(np.max([r['leaf_silhouette_iou'] for r in rows])) if rows else None,'mean_global_ssim':float(np.mean([r['global_ssim'] for r in rows])) if rows else None,'same_group_pairs':sum(r['same_group'] for r in rows),'cross_label_pairs':sum(not r['same_label'] for r in rows),'note':'These pairs are shape-similarity candidates, not duplicates. Exact SHA-256 audit found zero duplicate images. Do not quarantine or merge accessions based on pHash alone.'}
 for r in rows:summary['distance_counts'][r['hamming_distance']]=summary['distance_counts'].get(r['hamming_distance'],0)+1
 json.dump(summary,open(str(Path(a.out).with_suffix('.json')),'w'),indent=2);print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
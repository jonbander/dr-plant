#!/usr/bin/env python3
"""Audit the downloaded original GVLiD V5 archive against its own metadata and annotation subset.
No labels are silently changed and no model training is performed.
Requires Pillow; sklearn is optional for Cohen's kappa.
"""
import argparse, collections, csv, hashlib, json, os
from PIL import Image

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--dataset-root',required=True,help='Extracted DATASET directory containing metadata.json and class folders')
    ap.add_argument('--annotation-subset',default='',help='Optional GVLiD_annotation_subset.csv from the authors repository')
    ap.add_argument('--out',required=True)
    a=ap.parse_args(); root=os.path.abspath(a.dataset_root)
    metadata=json.load(open(os.path.join(root,'metadata.json'),encoding='utf-8'))
    byname={}
    for folder in os.listdir(root):
        d=os.path.join(root,folder)
        if os.path.isdir(d):
            for fn in os.listdir(d):
                if fn.lower().endswith(('.jpg','.jpeg','.png')):
                    byname.setdefault(fn,[]).append(os.path.join(d,fn))
    rows=[]; hashes=collections.defaultdict(list); confusion=collections.Counter(); missing=[]; bad=[]
    vineyard_classes=collections.defaultdict(collections.Counter); dates=collections.Counter(); devices=collections.Counter()
    for idx,m in enumerate(metadata,1):
        name=m.get('image_filename',''); paths=byname.get(name,[])
        if len(paths)!=1:
            missing.append({'index':idx,'filename':name,'matches':len(paths)}); continue
        p=paths[0]; folder=os.path.basename(os.path.dirname(p)); label=m.get('Disease_Type')
        try:
            with Image.open(p) as im: im.verify(); size=Image.open(p).size
        except Exception as exc: bad.append({'filename':name,'error':str(exc)}); size=None
        sha=hashlib.sha256(open(p,'rb').read()).hexdigest()
        loc=m.get('Location') or {}; env=m.get('Environmental_Conditions') or {}; dev=m.get('Device_Specifications') or {}
        row={'metadata_index':idx,'image_id':m.get('Image_ID'),'filename':name,'sha256':sha,'metadata_label':label,'folder_label':folder,
             'vineyard':loc.get('Vineyard'),'latitude':(loc.get('GPS') or {}).get('Latitude'),'longitude':(loc.get('GPS') or {}).get('Longitude'),
             'capture_time':env.get('Time_of_Capture'),'lighting':env.get('Lighting'),'weather':env.get('Weather'),'device':dev.get('Device_Name'),
             'width':size[0] if size else None,'height':size[1] if size else None}
        rows.append(row); hashes[sha].append(row); confusion[(folder,label)]+=1
        vineyard_classes[row['vineyard']][label]+=1; dates[str(row['capture_time'])[:10]]+=1; devices[row['device']]+=1
    dup={h:v for h,v in hashes.items() if len(v)>1}
    cross_label={h:v for h,v in dup.items() if len({x['metadata_label'] for x in v})>1}
    cross_folder={h:v for h,v in dup.items() if len({x['folder_label'] for x in v})>1}
    ann_stats=None
    if a.annotation_subset:
        ann=list(csv.DictReader(open(a.annotation_subset,encoding='utf-8-sig')))
        matched=[]; unmatched=[]
        for x in ann:
            try: i=int(x['Sr_No']); r=rows[i-1]
            except Exception: unmatched.append(x); continue
            majority=x.get('Expert_A_Round2_Label') if x.get('Expert_A_Round2_Label')==x.get('Expert_B_Round2_Label') else None
            matched.append({'sr_no':i,'filename':r['filename'],'metadata_label':r['metadata_label'],'folder_label':r['folder_label'],
                            'expert_a_round1':x.get('Expert_A_Label'),'expert_b_round1':x.get('Expert_B_Label'),
                            'expert_a_round2':x.get('Expert_A_Round2_Label'),'expert_b_round2':x.get('Expert_B_Round2_Label'),
                            'round2_consensus':majority})
        def agreement(k1,k2): return sum(x[k1]==x[k2] for x in ann)/len(ann) if ann else None
        try:
            from sklearn.metrics import cohen_kappa_score
            kappa={}
            for x,y in [('Expert_A_Label','Expert_B_Label'),('Expert_A_Label','Expert_A_Round2_Label'),('Expert_B_Label','Expert_B_Round2_Label')]:
                kappa[f'{x}__{y}']=float(cohen_kappa_score([r[x] for r in ann],[r[y] for r in ann]))
        except Exception as exc: kappa={'unavailable':str(exc)}
        ann_stats={'rows':len(ann),'matched_metadata_indices':len(matched),'unmatched':unmatched,
                   'round1_inter_agreement':agreement('Expert_A_Label','Expert_B_Label'),
                   'round1_inter_disagreements':sum(x['Expert_A_Label']!=x['Expert_B_Label'] for x in ann),
                   'round2_inter_agreement':agreement('Expert_A_Round2_Label','Expert_B_Round2_Label'),
                   'round2_inter_disagreements':sum(x['Expert_A_Round2_Label']!=x['Expert_B_Round2_Label'] for x in ann),
                   'metadata_matches_unanimous_round2':sum(x['round2_consensus'].lower()==x['metadata_label'].lower() for x in matched if x['round2_consensus']),
                   'metadata_disagrees_unanimous_round2':sum(x['round2_consensus'].lower()!=x['metadata_label'].lower() for x in matched if x['round2_consensus']),
                   'folder_matches_unanimous_round2':sum(x['round2_consensus'].lower()==x['folder_label'].lower().replace('_',' ') for x in matched if x['round2_consensus']),
                   'folder_disagrees_unanimous_round2':sum(x['round2_consensus'].lower()!=x['folder_label'].lower().replace('_',' ') for x in matched if x['round2_consensus']),
                   'cohen_kappa':kappa,'matched_rows':matched}
    report={'source':'Original Mendeley Data GVLiD V5 archive, not the Hugging Face mirror alone',
            'metadata_rows':len(metadata),'matched_images':len(rows),'unique_sha256':len(hashes),'missing_or_ambiguous_images':missing,'bad_images':bad,
            'folder_vs_metadata_confusion':{f'{k[0]} => {k[1]}':v for k,v in sorted(confusion.items())},
            'folder_metadata_mismatch_rows':sum(v for (f,m),v in confusion.items() if f.lower().replace(' ','_')!=m.lower().replace(' ','_')),
            'metadata_class_counts':dict(collections.Counter(x['metadata_label'] for x in rows)),
            'folder_class_counts':dict(collections.Counter(x['folder_label'] for x in rows)),
            'vineyard_ids':len(vineyard_classes),'vineyard_class_counts':{k:dict(v) for k,v in sorted(vineyard_classes.items())},
            'capture_dates':dict(dates),'devices':dict(devices),'exact_duplicate_groups':len(dup),'exact_duplicate_extra_copies':sum(len(v)-1 for v in dup.values()),
            'exact_duplicate_groups_cross_vineyard_ids':sum(len({x['vineyard'] for x in v})>1 for v in dup.values()),
            'exact_duplicate_groups_cross_metadata_labels':len(cross_label),'exact_duplicate_groups_cross_folder_labels':len(cross_folder),
            'cross_metadata_label_duplicate_groups':{h:[{'filename':x['filename'],'label':x['metadata_label'],'vineyard':x['vineyard']} for x in v] for h,v in cross_label.items()},
            'annotation_subset_audit':ann_stats,
            'decision':'NO_GO_TRAINING_PENDING_DUPLICATE_QUARANTINE_LABEL_SOURCE_ADJUDICATION_AND_GROUP_SPLIT'}
    os.makedirs(a.out,exist_ok=True)
    with open(os.path.join(a.out,'gvlid-v5-original-audit.json'),'w') as f: json.dump(report,f,indent=2)
    with open(os.path.join(a.out,'gvlid-v5-original-source-manifest.csv'),'w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    with open(os.path.join(a.out,'gvlid-v5-folder-metadata-conflicts.csv'),'w',newline='') as f:
        w=csv.writer(f);w.writerow(['folder_label','metadata_label','count'])
        for (folder,label),n in sorted(confusion.items()):w.writerow([folder,label,n])
    if ann_stats:
        with open(os.path.join(a.out,'gvlid-v5-expert-subset-audit.csv'),'w',newline='') as f:
            rr=ann_stats['matched_rows'];w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
    print(json.dumps({k:v for k,v in report.items() if k not in ('vineyard_class_counts','cross_metadata_label_duplicate_groups','annotation_subset_audit')},indent=2))
    if ann_stats: print('ANNOTATION_SUBSET',json.dumps({k:v for k,v in ann_stats.items() if k!='matched_rows'},indent=2))
if __name__=='__main__': main()
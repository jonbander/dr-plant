#!/usr/bin/env python3
"""Build a cultivar-morphology CV candidate split grouped by Dryad dvit accession.
This is not a disease split and does not authorize training. Requires numpy and scikit-learn.
"""
import argparse,csv,json,collections
from pathlib import Path

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--manifest',required=True);ap.add_argument('--out-dir',required=True);ap.add_argument('--n-splits',type=int,default=3);args=ap.parse_args()
 with open(args.manifest,newline='',encoding='utf-8-sig') as f: source=list(csv.DictReader(f))
 all_rows=len(source)
 rows=[r for r in source if r.get('key_match_count')=='1' and r.get('dvit') and r.get('cultivar')]
 excluded={'UNKNOWN','UNKNOWN CULTIVAR','UNKOWN CULTIVAR','NA','N/A','UNMAPPED','NONE'}
 rows=[r for r in rows if r['cultivar'].strip().upper() not in excluded]
 groups_per_class=collections.defaultdict(set)
 for r in rows:groups_per_class[r['cultivar']].add(r['dvit'])
 eligible={c for c,g in groups_per_class.items() if len(g)>=args.n_splits}
 rows=[r for r in rows if r['cultivar'] in eligible]
 if not rows:raise SystemExit('No eligible classes after filtering')
 dvit_labels=collections.defaultdict(set)
 for r in rows:dvit_labels[r['dvit']].add(r['cultivar'])
 if any(len(v)>1 for v in dvit_labels.values()):raise SystemExit('A dvit maps to multiple cultivar labels; quarantine before splitting')
 # Deterministic greedy stratified-group assignment. First allocate one accession per
 # cultivar to each fold, then balance remaining accessions by per-class and global image counts.
 by_class=collections.defaultdict(lambda:collections.defaultdict(list))
 for r in rows:by_class[r['cultivar']][r['dvit']].append(r)
 fold_images=[0]*args.n_splits; fold_groups=[0]*args.n_splits
 group_folds={}; class_fold=collections.defaultdict(collections.Counter)
 class_order=sorted(by_class,key=lambda c:(-len(by_class[c]),-sum(len(v) for v in by_class[c].values()),c))
 for cultivar in class_order:
  groups=sorted(by_class[cultivar].items(),key=lambda kv:(-len(kv[1]),kv[0]))
  # Guarantee each eligible cultivar is represented in each fold.
  for i,(dvit,items) in enumerate(groups):
   if i<args.n_splits:
    available=[f for f in range(args.n_splits) if f not in {group_folds[g] for g,_ in groups[:i]}]
    fold=min(available,key=lambda f:(fold_images[f],fold_groups[f],f))
   else:
    fold=min(range(args.n_splits),key=lambda f:(class_fold[cultivar][f],fold_images[f],fold_groups[f],f))
   group_folds[dvit]=fold;class_fold[cultivar][fold]+=len(items);fold_images[fold]+=len(items);fold_groups[fold]+=1
 for r in rows:
  r['fold']=str(group_folds[r['dvit']]);r['split']=f"fold_{r['fold']}"
 if any(len({group_folds[r['dvit']] for r in rows if r['dvit']==g})>1 for g in group_folds):raise SystemExit('dvit group leakage detected')
 missing=[c for c in sorted(eligible) if any(class_fold[c][f]==0 for f in range(args.n_splits))]
 if missing:raise SystemExit('Some cultivars missing from folds: '+', '.join(missing))
 out=Path(args.out_dir);out.mkdir(parents=True,exist_ok=True)
 fields=list(rows[0])
 with open(out/'dryad-vitis-cultivar-morphology-3fold-candidate.csv','w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(rows)
 summary={'task':'Vitis cultivar morphology classification only; not disease diagnosis','n_splits':args.n_splits,'assignment_method':'deterministic_greedy_stratified_group_assignment','group_key':'dvit accession ID (same accession cannot cross folds)',
          'images':len(rows),'unique_dvit_groups':len(group_folds),'cultivar_classes':len(eligible),'class_counts':dict(collections.Counter(r['cultivar'] for r in rows)),
          'fold_image_counts':{str(f):fold_images[f] for f in range(args.n_splits)},'fold_group_counts':{str(f):fold_groups[f] for f in range(args.n_splits)},'class_image_counts_by_fold':{c:{str(f):class_fold[c][f] for f in range(args.n_splits)} for c in sorted(eligible)},
          'dvit_group_leakage_count':0,'classes_missing_in_any_fold':missing,'excluded_rows_from_full_manifest':all_rows-len(rows),
          'status':'CANDIDATE_SPLIT_NOT_TRAINED','limitations':['Cultivar strings are source labels and may contain spelling variants; no silent synonym merge performed.','This controlled-lightbox dataset is not a field disease dataset.','43 images do not map to key.csv and are excluded; singleton/unknown cultivar labels are excluded from this split.','The split is a morphology research candidate only; Gold Mask review and Phase 0 gate remain open.']}
 json.dump(summary,open(out/'dryad-vitis-cultivar-morphology-3fold-summary.json','w'),indent=2)
 print(json.dumps(summary,indent=2))
if __name__=='__main__':main()
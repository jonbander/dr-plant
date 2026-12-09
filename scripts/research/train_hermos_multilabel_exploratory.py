#!/usr/bin/env python3
"""Narrow exploratory multi-label training on audited HERMOS V2 object labels.

Only the exact 490-image dog-quarantined manifest and pinned grape teacher are accepted.
This is an image-level multi-label experiment, not an object detector or production diagnosis.
"""
import argparse,csv,hashlib,json,random
from pathlib import Path
from collections import Counter
import numpy as np
import torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset,DataLoader
from torchvision import models,transforms
from sklearn.metrics import f1_score,precision_score,recall_score,classification_report

CLASSES=['dead arm','downy mildew','healthy','powdery mildew']
def sha(path):
 h=hashlib.sha256()
 with open(path,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
class HERMOS(Dataset):
 def __init__(self,rows,root,tf):self.rows,self.root,self.tf=rows,root,tf
 def __len__(self):return len(self.rows)
 def __getitem__(self,i):
  r=self.rows[i]
  with Image.open(self.root/r['relative_path']) as im:x=self.tf(im.convert('RGB'))
  labels=set(r['labels'].split('|'))
  y=torch.tensor([1.0 if c in labels else 0.0 for c in CLASSES],dtype=torch.float32)
  return x,y

def evaluate(model,loader,device):
 model.eval();ys=[];ps=[]
 with torch.inference_mode():
  for x,y in loader:
   prob=torch.sigmoid(model(x.to(device))).cpu().numpy();ys.append(y.numpy());ps.append((prob>=0.5).astype(np.int32))
 y=np.concatenate(ys);p=np.concatenate(ps)
 per={}
 for i,c in enumerate(CLASSES):
  per[c]={'precision':float(precision_score(y[:,i],p[:,i],zero_division=0)),'recall':float(recall_score(y[:,i],p[:,i],zero_division=0)),'f1':float(f1_score(y[:,i],p[:,i],zero_division=0)),'support':int(y[:,i].sum()),'predicted_positive':int(p[:,i].sum())}
 return {'macro_f1':float(f1_score(y,p,average='macro',zero_division=0)),'micro_f1':float(f1_score(y,p,average='micro',zero_division=0)),'exact_match':float(np.mean(np.all(y==p,axis=1))),'per_class':per,'samples':len(y)}

def main():
 p=argparse.ArgumentParser();p.add_argument('--epochs',type=int,default=5);p.add_argument('--batch-size',type=int,default=16);p.add_argument('--learning-rate',type=float,default=0.00005);p.add_argument('--seed',type=int,default=42);a=p.parse_args()
 repo=Path(__file__).resolve().parents[2]
 root=Path('/workspace/research-data/hermos-v2/extracted/j4xs3kh3fd-2/Images')
 manifest=repo/'research/2026-12/hermos-v2/training-multilabel-manifest.csv'
 teacher=repo/'results/grape-morphology-fusion-2026-11-26/grape-leaf-health-teacher-best.pt'
 out=repo/'results/hermos-v2-multilabel-exploratory-2026-12-09';out.mkdir(parents=True,exist_ok=True)
 expected_manifest='a8d3b245c883fa5d8d78dad105ab3e31ff401b1833e9f8d319f597b8333bf3bc'
 expected_teacher=''
 if sha(manifest)!=expected_manifest:raise SystemExit('STOP: HERMOS manifest SHA mismatch')
 if not teacher.is_file():raise SystemExit('STOP: teacher checkpoint missing')
 if a.epochs>8 or a.batch_size>32:raise SystemExit('STOP: exploratory run cap exceeded')
 rows=list(csv.DictReader(manifest.open(newline='',encoding='utf-8-sig')))
 for r in rows:
  q=root/r['relative_path']
  if not q.is_file() or sha(q)!=r['sha256']:raise SystemExit('STOP: image missing/SHA mismatch: '+r['relative_path'])
  if r['evidence_status']!='reported_dataset_annotation_not_independently_reviewed':raise SystemExit('STOP: unexpected label evidence')
 groups={s:{r['group_id'] for r in rows if r['split']==s} for s in ('train','validation','test')}
 if groups['train']&groups['validation'] or groups['train']&groups['test'] or groups['validation']&groups['test']:raise SystemExit('STOP: pHash group leakage')
 random.seed(a.seed);np.random.seed(a.seed);torch.manual_seed(a.seed)
 train_tf=transforms.Compose([transforms.Resize((176,176)),transforms.RandomResizedCrop(160,scale=(.78,1.0)),transforms.RandomHorizontalFlip(),transforms.RandomRotation(10),transforms.ColorJitter(brightness=.12,contrast=.12,saturation=.1,hue=.01),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
 eval_tf=transforms.Compose([transforms.Resize((160,160)),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
 loaders={}
 for s in ('train','validation','test'):
  subset=[r for r in rows if r['split']==s]
  loaders[s]=DataLoader(HERMOS(subset,root,train_tf if s=='train' else eval_tf),batch_size=a.batch_size,shuffle=s=='train',num_workers=0)
 teacher_payload=torch.load(teacher,map_location='cpu',weights_only=False)
 model=models.mobilenet_v3_small(weights=None)
 model.classifier[3]=nn.Linear(model.classifier[3].in_features,len(teacher_payload['classes']))
 model.load_state_dict(teacher_payload['model'],strict=True)
 model.classifier[3]=nn.Linear(model.classifier[3].in_features,len(CLASSES))
 for param in model.parameters():param.requires_grad=False
 for block in list(model.features.children())[-2:]:
  for param in block.parameters():param.requires_grad=True
 for param in model.classifier.parameters():param.requires_grad=True
 device=torch.device('cpu');model.to(device)
 counts=np.array([sum(c in r['labels'].split('|') for r in rows if r['split']=='train') for c in CLASSES],dtype=np.float32)
 pos_weight=torch.tensor(np.clip((len(loaders['train'].dataset)-counts)/np.maximum(counts,1),1,4),dtype=torch.float32)
 loss_fn=nn.BCEWithLogitsLoss(pos_weight=pos_weight)
 opt=torch.optim.AdamW((x for x in model.parameters() if x.requires_grad),lr=a.learning_rate)
 resume_path=out/'training-checkpoint.pt'
 start_epoch=1;best=-1;best_state=None;history=[]
 if resume_path.is_file():
  prior=torch.load(resume_path,map_location='cpu',weights_only=False)
  if prior.get('classes')!=CLASSES: raise SystemExit('STOP: checkpoint class mismatch')
  model.load_state_dict(prior['state_dict'],strict=True);opt.load_state_dict(prior['optimizer'])
  start_epoch=int(prior['epoch'])+1;best_state=prior.get('best_state');history=list(prior.get('history',[]))
  best=max((float(x.get('validation_macro_f1',-1)) for x in history),default=-1)
  print(f'Resuming from checkpoint epoch={start_epoch-1}; previous_best_val_macro_f1={best:.4f}',flush=True)
 print(f'Device=cpu; images={len(rows)}; train={len(loaders["train"].dataset)} validation={len(loaders["validation"].dataset)} test={len(loaders["test"].dataset)}; labels={CLASSES}',flush=True)
 for epoch in range(start_epoch,a.epochs+1):
  model.train();total=0;seen=0
  for step,(x,y) in enumerate(loaders['train'],1):
   opt.zero_grad(set_to_none=True);loss=loss_fn(model(x),y);loss.backward();opt.step();total+=loss.item()*len(y);seen+=len(y)
  val=evaluate(model,loaders['validation'],device)
  history.append({'epoch':epoch,'train_loss':total/max(seen,1),'validation_macro_f1':val['macro_f1'],'validation_micro_f1':val['micro_f1'],'validation_exact_match':val['exact_match']})
  if val['macro_f1']>best:best=val['macro_f1'];best_state={k:v.detach().cpu().clone() for k,v in model.state_dict().items()}
  torch.save({'epoch':epoch,'state_dict':model.state_dict(),'optimizer':opt.state_dict(),'best_state':best_state,'classes':CLASSES,'history':history},out/'training-checkpoint.pt')
  print(f'Epoch {epoch}/{a.epochs}: loss={total/max(seen,1):.4f} val_macro_f1={val["macro_f1"]:.4f} val_micro_f1={val["micro_f1"]:.4f} best={best:.4f}',flush=True)
 model.load_state_dict(best_state);test=evaluate(model,loaders['test'],device)
 torch.save({'state_dict':best_state,'classes':CLASSES,'architecture':'mobilenet_v3_small','output':'multi_label_sigmoid'},out/'best-model.pt')
 metrics={'status':'exploratory_non_independent_multilabel_candidate','task':'image-level multi-label presence classification derived from Pascal VOC object labels','classes':CLASSES,'images':len(rows),'split_counts':{s:sum(r['split']==s for r in rows) for s in ('train','validation','test')},'groups_by_split':{s:len(groups[s]) for s in groups},'epochs':a.epochs,'learning_rate':a.learning_rate,'batch_size':a.batch_size,'initialized_from':str(teacher),'teacher_classes':teacher_payload['classes'],'best_validation_macro_f1':best,'test':test,'history':history,'limitations':['HERMOS labels are dataset annotations and have not been independently expert-reviewed by Dr.Plant.','No biological vineyard/plant/session IDs; pHash-only group split is not an independent field split.','Image-level labels are derived from bounding-box labels; co-occurring healthy and disease objects are represented as multi-label.','Dog labels were quarantined; four remaining classes only.','The Mendeley landing page claims CC BY 4.0 but file-level rights and weight-distribution permission were not independently verified; keep artifacts local research-only.','This is not an object detector and does not localize lesions.','Not production validated and not integrated into the app classifier.']}
 (out/'metrics.json').write_text(json.dumps(metrics,ensure_ascii=False,indent=2)+'\n')
 torch.onnx.export(model,torch.zeros(1,3,160,160),str(out/'hermos-multilabel-mobilenetv3-small.onnx'),input_names=['input'],output_names=['logits'],opset_version=17,dynamo=False)
 print(json.dumps({'best_validation_macro_f1':best,'test':test,'output':str(out)},ensure_ascii=False),flush=True)
if __name__=='__main__':main()
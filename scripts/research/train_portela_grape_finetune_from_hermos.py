#!/usr/bin/env python3
"""Fine-tune the HERMOS feature extractor on a date-grouped Portela field dataset.

Research-only. Portela labels are source annotations; date groups are not verified vineyards.
"""
import csv,hashlib,json,random
from pathlib import Path
from collections import Counter
import numpy as np
import torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset,DataLoader
from torchvision import models,transforms
from sklearn.metrics import f1_score,precision_score,recall_score,confusion_matrix,classification_report

CLASSES=['Downy Mildew','Esca Complex','Erineum Mite','Healthy','Powdery Mildew']
ROOT=Path('/workspace/research-data/portela-grape-2026/extracted/resized')
REPO=Path(__file__).resolve().parents[2]
MANIFEST=REPO/'research/2026-12/portela-grape-v1-training-manifest.csv'
INIT=REPO/'results/hermos-v2-multilabel-exploratory-2026-12-09/training-checkpoint.pt'
OUT=REPO/'results/portela-grape-v1-finetune-from-hermos-2026-12-09'
def sha(p):
 h=hashlib.sha256()
 with open(p,'rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
class DS(Dataset):
 def __init__(self,rows,tf):self.rows,self.tf=rows,tf
 def __len__(self):return len(self.rows)
 def __getitem__(self,i):
  r=self.rows[i]
  with Image.open(ROOT/r['path']) as im:x=self.tf(im.convert('RGB'))
  return x,CLASSES.index(r['label'])
def metrics(model,loader,device):
 model.eval();ys=[];ps=[]
 with torch.inference_mode():
  for x,y in loader:
   z=model(x.to(device));ps.extend(z.argmax(1).cpu().numpy().tolist());ys.extend(y.numpy().tolist())
 return {'accuracy':float(np.mean(np.array(ys)==np.array(ps))),'macro_f1':float(f1_score(ys,ps,average='macro')),'per_class':{c:{'precision':float(precision_score(ys,ps,labels=[i],average='micro',zero_division=0)),'recall':float(recall_score(ys,ps,labels=[i],average='micro',zero_division=0)),'f1':float(f1_score(ys,ps,labels=[i],average='micro',zero_division=0)),'support':int(sum(v==i for v in ys)),'predicted':int(sum(v==i for v in ps))} for i,c in enumerate(CLASSES)},'confusion_matrix':confusion_matrix(ys,ps,labels=list(range(len(CLASSES)))).tolist(),'samples':len(ys)}
def main():
 OUT.mkdir(parents=True,exist_ok=True);random.seed(42);np.random.seed(42);torch.manual_seed(42);torch.set_num_threads(2)
 rows=list(csv.DictReader(MANIFEST.open(encoding='utf-8-sig')))
 if len(rows)!=5255:raise SystemExit(f'expected 5255 cleaned rows, got {len(rows)}')
 groups={s:{r['group_id'] for r in rows if r['split']==s} for s in ['train','validation','test']}
 if any(groups[a]&groups[b] for a,b in [('train','validation'),('train','test'),('validation','test')]):raise SystemExit('group leakage')
 for r in rows:
  p=ROOT/r['path']
  if not p.is_file() or sha(p)!=r['sha256']:raise SystemExit('missing/SHA mismatch: '+r['path'])
 counts=Counter(r['label'] for r in rows if r['split']=='train')
 tf_train=transforms.Compose([transforms.Resize((176,176)),transforms.RandomResizedCrop(160,scale=(.78,1.0)),transforms.RandomHorizontalFlip(),transforms.RandomRotation(12),transforms.ColorJitter(brightness=.12,contrast=.12,saturation=.1,hue=.01),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
 tf_eval=transforms.Compose([transforms.Resize((160,160)),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
 loaders={s:DataLoader(DS([r for r in rows if r['split']==s],tf_train if s=='train' else tf_eval),batch_size=16,shuffle=s=='train',num_workers=0) for s in ['train','validation','test']}
 prior=torch.load(INIT,map_location='cpu',weights_only=False); old=prior['best_state']
 model=models.mobilenet_v3_small(weights=None); model.classifier[3]=nn.Linear(model.classifier[3].in_features,4);model.load_state_dict(old,strict=True)
 old_head=model.classifier[3];new_head=nn.Linear(old_head.in_features,len(CLASSES))
 # Transfer only exact shared class semantics. Do not equate dead arm with Esca or generic mites with erineum mite.
 old_classes=['dead arm','downy mildew','healthy','powdery mildew']
 with torch.no_grad():
  for name in ['Downy Mildew','Healthy','Powdery Mildew']:
   oi=old_classes.index(name.lower());ni=CLASSES.index(name)
   new_head.weight[ni].copy_(old_head.weight[oi]);new_head.bias[ni].copy_(old_head.bias[oi])
 model.classifier[3]=new_head
 for p in model.parameters():p.requires_grad=False
 for block in list(model.features.children())[-2:]:
  for p in block.parameters():p.requires_grad=True
 for p in model.classifier.parameters():p.requires_grad=True
 device=torch.device('cpu');model.to(device)
 n=len(loaders['train'].dataset);weights=torch.tensor([n/(len(CLASSES)*max(counts[c],1)) for c in CLASSES],dtype=torch.float32).clamp(.5,2.)
 loss_fn=nn.CrossEntropyLoss(weight=weights);opt=torch.optim.AdamW((p for p in model.parameters() if p.requires_grad),lr=0.00002,weight_decay=0.0001)
 best=-1;best_state=None;history=[];start_epoch=1;epochs=12
 resume=OUT/'training-checkpoint.pt'
 if resume.is_file():
  prev=torch.load(resume,map_location='cpu',weights_only=False)
  if prev.get('classes')!=CLASSES: raise SystemExit('checkpoint class mismatch')
  model.load_state_dict(prev['state_dict'],strict=True);opt.load_state_dict(prev['optimizer'])
  start_epoch=int(prev['epoch'])+1;best_state=prev.get('best_state');history=list(prev.get('history',[]))
  best=max((float(x.get('validation_macro_f1',-1)) for x in history),default=-1)
  print(f'resuming epoch {start_epoch-1}; best validation macro-F1={best:.4f}',flush=True)
 print({'device':'cpu','counts':{s:len(loaders[s].dataset) for s in loaders},'train_class_counts':dict(counts),'group_counts':{s:len(groups[s]) for s in groups}},flush=True)
 for epoch in range(start_epoch,epochs+1):
  model.train();total=0;seen=0
  for x,y in loaders['train']:
   opt.zero_grad(set_to_none=True);loss=loss_fn(model(x),y);loss.backward();opt.step();total+=loss.item()*len(y);seen+=len(y)
  val=metrics(model,loaders['validation'],device);history.append({'epoch':epoch,'train_loss':total/max(seen,1),'validation_accuracy':val['accuracy'],'validation_macro_f1':val['macro_f1']})
  if val['macro_f1']>best:best=val['macro_f1'];best_state={k:v.detach().cpu().clone() for k,v in model.state_dict().items()}
  torch.save({'epoch':epoch,'state_dict':model.state_dict(),'optimizer':opt.state_dict(),'best_state':best_state,'classes':CLASSES,'history':history},OUT/'training-checkpoint.pt')
  print(f'epoch={epoch} loss={total/max(seen,1):.4f} val_acc={val["accuracy"]:.4f} val_macro_f1={val["macro_f1"]:.4f} best={best:.4f}',flush=True)
 model.load_state_dict(best_state);test=metrics(model,loaders['test'],device)
 torch.save({'state_dict':best_state,'classes':CLASSES,'architecture':'mobilenet_v3_small','initialized_from':'HERMOS V2 multi-label best checkpoint','input_size':160},OUT/'best-model.pt')
 torch.onnx.export(model,torch.zeros(1,3,160,160),str(OUT/'portela-grape-five-class-mobilenetv3-small.onnx'),input_names=['input'],output_names=['logits'],opset_version=17,dynamo=False,dynamic_axes={'input':{0:'batch'},'logits':{0:'batch'}})
 result={'status':'research_only_date_grouped_field_candidate','dataset':'Portela North Portugal grape field data','images':len(rows),'split_counts':{s:len(loaders[s].dataset) for s in loaders},'groups_by_split':{s:len(groups[s]) for s in groups},'train_class_counts':dict(counts),'classes':CLASSES,'epochs':epochs,'initialized_from':'results/hermos-v2-multilabel-exploratory-2026-12-09/training-checkpoint.pt best_state','transferred_output_rows':['Downy Mildew','Healthy','Powdery Mildew'],'new_output_rows_randomly_initialized':['Esca Complex','Erineum Mite'],'best_validation_macro_f1':best,'test':test,'history':history,'limitations':['Portela labels are source-provided and not independently expert-reviewed by Dr.Plant.','Grouping uses filename capture date plus pHash duplicate links; no verified vineyard/plant/session identifiers.','Only 16 merged date groups; test and validation are date-held-out but not site-held-out.','12 records were excluded: duplicate/near-duplicate pairs and one cross-label pair.','This is source-domain fine-tuning, not Syrian field validation.','The HERMOS teacher was multi-label; only semantically identical downy, healthy and powdery output rows were transferred. Dead arm was not mapped to Esca; generic mites were not mapped to Erineum Mite.','Research-only; not an app production route.']}
 (OUT/'metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps({'best_validation_macro_f1':best,'test':test},ensure_ascii=False),flush=True)
if __name__=='__main__':main()
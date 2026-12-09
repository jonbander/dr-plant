#!/usr/bin/env python3
"""Low-LR full-network refinement candidate from the best date-grouped Portela checkpoint."""
import csv,json,random
from pathlib import Path
from collections import Counter
import numpy as np,torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset,DataLoader
from torchvision import models,transforms
from sklearn.metrics import f1_score,accuracy_score,classification_report
REPO=Path(__file__).resolve().parents[2];ROOT=Path('/workspace/research-data/portela-grape-2026/extracted/resized');MAN=REPO/'research/2026-12/portela-grape-v1-training-manifest.csv';INIT=REPO/'results/portela-grape-v1-finetune-from-hermos-2026-12-09/best-model.pt';OUT=REPO/'results/portela-grape-v1-full-unfreeze-refinement-2026-12-09';CLASSES=['Downy Mildew','Esca Complex','Erineum Mite','Healthy','Powdery Mildew']
class DS(Dataset):
 def __init__(self,r,t):self.r,self.t=r,t
 def __len__(self):return len(self.r)
 def __getitem__(self,i):
  x=self.r[i]
  with Image.open(ROOT/x['path']) as im:a=self.t(im.convert('RGB'))
  return a,CLASSES.index(x['label'])
def ev(m,l):
 m.eval();y=[];p=[]
 with torch.inference_mode():
  for x,t in l:y.extend(t.tolist());p.extend(m(x).argmax(1).tolist())
 return {'accuracy':float(accuracy_score(y,p)),'macro_f1':float(f1_score(y,p,average='macro')),'report':classification_report(y,p,labels=list(range(5)),target_names=CLASSES,output_dict=True,zero_division=0),'samples':len(y)}
def main():
 random.seed(47);np.random.seed(47);torch.manual_seed(47);torch.set_num_threads(2);OUT.mkdir(parents=True,exist_ok=True)
 rows=list(csv.DictReader(MAN.open(encoding='utf-8-sig')));sets={s:[x for x in rows if x['split']==s] for s in ['train','validation','test']}
 aug=transforms.Compose([transforms.Resize((176,176)),transforms.RandomResizedCrop(160,scale=(.72,1.0)),transforms.RandomHorizontalFlip(),transforms.RandomRotation(15),transforms.ColorJitter(brightness=.15,contrast=.15,saturation=.12,hue=.015),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))]);evtf=transforms.Compose([transforms.Resize((160,160)),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
 loaders={s:DataLoader(DS(sets[s],aug if s=='train' else evtf),batch_size=16,shuffle=s=='train',num_workers=0) for s in sets}
 payload=torch.load(INIT,map_location='cpu',weights_only=False);m=models.mobilenet_v3_small(weights=None);m.classifier[3]=nn.Linear(m.classifier[3].in_features,5);m.load_state_dict(payload['state_dict']);m.train()
 for p in m.parameters():p.requires_grad=True
 counts=Counter(x['label'] for x in sets['train']);n=len(sets['train']);w=torch.tensor([n/(5*counts[c]) for c in CLASSES],dtype=torch.float32).clamp(.5,2.)
 opt=torch.optim.AdamW([{'params':m.features.parameters(),'lr':2e-6},{'params':m.classifier.parameters(),'lr':1e-5}],weight_decay=0.0002);lossf=nn.CrossEntropyLoss(weight=w);best=-1;best_state=None;hist=[]
 for ep in range(1,7):
  m.train();tot=0;seen=0
  for x,y in loaders['train']:
   opt.zero_grad(set_to_none=True);loss=lossf(m(x),y);loss.backward();opt.step();tot+=loss.item()*len(y);seen+=len(y)
  val=ev(m,loaders['validation']);hist.append({'epoch':ep,'train_loss':tot/seen,'validation_accuracy':val['accuracy'],'validation_macro_f1':val['macro_f1']})
  if val['macro_f1']>best:best=val['macro_f1'];best_state={k:v.detach().cpu().clone() for k,v in m.state_dict().items()}
  torch.save({'epoch':ep,'state_dict':m.state_dict(),'best_state':best_state,'optimizer':opt.state_dict(),'classes':CLASSES,'history':hist},OUT/'training-checkpoint.pt')
  print(f'epoch={ep} loss={tot/seen:.4f} val_acc={val["accuracy"]:.4f} val_macro_f1={val["macro_f1"]:.4f} best={best:.4f}',flush=True)
 m.load_state_dict(best_state);test=ev(m,loaders['test']);torch.save({'state_dict':best_state,'classes':CLASSES,'architecture':'mobilenet_v3_small','initialized_from':str(INIT),'fine_tuning':'all layers unfrozen, discriminative low learning rates'},OUT/'best-model.pt')
 torch.onnx.export(m,torch.zeros(1,3,160,160),str(OUT/'portela-grape-five-class-full-unfreeze.onnx'),input_names=['input'],output_names=['logits'],opset_version=17,dynamo=False,dynamic_axes={'input':{0:'batch'},'logits':{0:'batch'}})
 result={'status':'research_only_refinement_candidate','initialized_from':str(INIT),'train_images':len(sets['train']),'validation_images':len(sets['validation']),'test_images':len(sets['test']),'train_groups':len({x['group_id'] for x in sets['train']}),'validation_groups':len({x['group_id'] for x in sets['validation']}),'test_groups':len({x['group_id'] for x in sets['test']}),'epochs':6,'optimizer':'AdamW; features lr=2e-6, classifier lr=1e-5','best_validation_macro_f1':best,'test':test,'history':hist,'decision':'compare to prior Portela checkpoint on validation; test results are exploratory because the holdout was previously inspected during this iterative cycle.','limitations':['Same date-grouped Portela source; no verified vineyard/site/plant IDs.','Source labels remain unreviewed by independent plant pathologist.','No Syrian field validation or open-set rejection.']}
 (OUT/'metrics.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('FINAL',json.dumps({'best_validation_macro_f1':best,'test_accuracy':test['accuracy'],'test_macro_f1':test['macro_f1']}),flush=True)
if __name__=='__main__':main()
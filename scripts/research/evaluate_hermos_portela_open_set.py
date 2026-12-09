#!/usr/bin/env python3
"""External open-set stress probe for HERMOS multi-label candidate on Portela field images."""
import json
from pathlib import Path
from collections import Counter
import numpy as np
from PIL import Image
import torch
from torch import nn
from torchvision import models,transforms
from sklearn.metrics import f1_score,precision_score,recall_score
ROOT=Path('/workspace/research-data/portela-grape-2026/extracted/resized')
MODEL=Path('results/hermos-v2-multilabel-exploratory-2026-12-09/hermos-multilabel-mobilenetv3-small.onnx')
CLASSES=['dead arm','downy mildew','healthy','powdery mildew']
MAPPING={'Downy Mildew':'downy mildew','Healthy':'healthy','Powdery Mildew':'powdery mildew'}
UNKNOWN=['Esca Complex','Erineum Mite']
TF=transforms.Compose([transforms.Resize((160,160)),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))])
def main():
 ck=torch.load('results/hermos-v2-multilabel-exploratory-2026-12-09/training-checkpoint.pt',map_location='cpu',weights_only=False)
 model=models.mobilenet_v3_small(weights=None);model.classifier[3]=nn.Linear(model.classifier[3].in_features,4);model.load_state_dict(ck['best_state']);model.eval()
 files=[]
 for folder in sorted(p for p in ROOT.iterdir() if p.is_dir()):
  for p in sorted(folder.iterdir()):
   if p.suffix.lower() in {'.jpg','.jpeg','.png'}: files.append((folder.name,p))
 probs=[]; labels=[]; sources=[]
 for start in range(0,len(files),24):
  batch=[]
  for folder,p in files[start:start+24]:
   with Image.open(p) as im: batch.append(TF(im.convert('RGB')).numpy())
   y=[0]*len(CLASSES)
   if folder in MAPPING: y[CLASSES.index(MAPPING[folder])]=1
   labels.append(y);sources.append(folder)
  x=np.stack(batch).astype(np.float32)
  with torch.inference_mode(): z=model(torch.from_numpy(x)).numpy()
  probs.extend((1/(1+np.exp(-z))).tolist())
 y=np.asarray(labels,dtype=np.int32); p=(np.asarray(probs)>=0.5).astype(np.int32)
 result={'status':'external_open_set_stress_test_not_acceptance','model':'hermos-v2-multilabel-exploratory-2026-12-09','dataset':'Portela North Portugal field grape dataset','samples':len(files),'threshold':0.5,'folder_counts':dict(Counter(sources)),'direct_mapped_classes':{},'unseen_class_contamination':{},'limitations':['Portela source labels are dataset-provided, not independently adjudicated here.','HERMOS has no Esca or Erineum Mite output; these classes are treated as unseen, not as negative labels for all tasks.','The HERMOS model has no calibrated abstention mechanism; any triggered known label on unseen categories is a warning, not a formal false-positive diagnosis.','Different source domains and acquisition protocols; this is a stress test, not a representative field benchmark.']}
 for c in MAPPING.values():
  i=CLASSES.index(c);result['direct_mapped_classes'][c]={'precision':float(precision_score(y[:,i],p[:,i],zero_division=0)),'recall':float(recall_score(y[:,i],p[:,i],zero_division=0)),'f1':float(f1_score(y[:,i],p[:,i],zero_division=0)),'support':int(y[:,i].sum()),'predicted_positive':int(p[:,i].sum())}
 for c in UNKNOWN:
  ix=np.array([s==c for s in sources]); pred=p[ix]
  result['unseen_class_contamination'][c]={'samples':int(ix.sum()),'any_known_label_triggered_fraction':float(np.mean(np.any(pred==1,axis=1))),'per_output_trigger_fraction':{CLASSES[j]:float(np.mean(pred[:,j])) for j in range(len(CLASSES))}}
 result['overall_any_label_fraction']=float(np.mean(np.any(p==1,axis=1)))
 out=Path('results/hermos-v2-multilabel-exploratory-2026-12-09/portela-open-set-probe.json');out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=='__main__':main()
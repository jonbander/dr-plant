import csv,json,torch,numpy as np,onnxruntime as ort
from pathlib import Path
from PIL import Image
from torch import nn
from torchvision import models,transforms
repo=Path(__file__).resolve().parents[2];root=Path('/workspace/research-data/portela-grape-2026/extracted/resized');out=repo/'results/portela-grape-v1-finetune-from-hermos-2026-12-09'
rows=[r for r in csv.DictReader((repo/'research/2026-12/portela-grape-v1-training-manifest.csv').open(encoding='utf-8-sig')) if r['split']=='test']
ck=torch.load(out/'training-checkpoint.pt',map_location='cpu',weights_only=False);m=models.mobilenet_v3_small(weights=None);m.classifier[3]=nn.Linear(m.classifier[3].in_features,5);m.load_state_dict(ck['best_state']);m.eval();s=ort.InferenceSession(str(out/'portela-grape-five-class-mobilenetv3-small.onnx'),providers=['CPUExecutionProvider'])
tf=transforms.Compose([transforms.Resize((160,160)),transforms.ToTensor(),transforms.Normalize((.485,.456,.406),(.229,.224,.225))]);maxd=0;n=0
for st in range(0,len(rows),32):
 xs=[]
 for r in rows[st:st+32]:
  with Image.open(root/r['path']) as im:xs.append(tf(im.convert('RGB')).numpy())
 x=np.stack(xs).astype(np.float32)
 with torch.inference_mode():a=m(torch.from_numpy(x)).numpy()
 b=s.run(['logits'],{'input':x})[0];maxd=max(maxd,float(np.max(np.abs(a-b))));n+=len(x)
res={'status':'PASS' if maxd<1e-4 else 'FAIL','test_images_compared':n,'max_absolute_logit_difference':maxd,'tolerance':1e-4,'providers':s.get_providers(),'dynamic_batch':True};(out/'onnx-validation.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res))
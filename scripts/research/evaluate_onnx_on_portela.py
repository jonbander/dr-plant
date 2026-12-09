#!/usr/bin/env python3
"""Exploratory cross-domain inference of existing Dr.Plant grape ONNX candidates on Portela V1.
This does NOT train models and does NOT treat source folder labels as laboratory ground truth.
Requires onnxruntime, numpy, Pillow.
"""
import argparse, collections, csv, json, math
from pathlib import Path
import numpy as np
from PIL import Image
import onnxruntime as ort

MODELS = {
    'grape-fusion-v1': {
        'dir': 'grape-fusion-v1',
        'label_map': {
            'Downy Mildew': ('Downy_Mildew', 'direct'),
            'Healthy': ('Healthy', 'direct'),
            'Erineum Mite': ('Mites', 'related_generic'),
            'Esca Complex': (None, 'out_of_scope'),
            'Powdery Mildew': (None, 'out_of_scope'),
        },
    },
    'gvlid-esca-v1': {
        'dir': 'gvlid-esca-v1',
        'label_map': {
            'Esca Complex': ('Esca', 'related_disease_complex'),
            'Healthy': ('Healthy', 'direct'),
            'Downy Mildew': (None, 'out_of_scope'),
            'Erineum Mite': (None, 'out_of_scope'),
            'Powdery Mildew': (None, 'out_of_scope'),
        },
    },
}

def preprocess(path, size):
    with Image.open(path) as im:
        im = im.convert('RGB').resize((size, size), Image.Resampling.BILINEAR)
        arr = np.asarray(im, dtype=np.float32) / 255.0
    mean=np.array([0.485,0.456,0.406],dtype=np.float32)
    std=np.array([0.229,0.224,0.225],dtype=np.float32)
    arr=(arr-mean)/std
    return np.transpose(arr,(2,0,1))

def softmax(x):
    x=x-np.max(x); e=np.exp(x); return e/e.sum()

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--dataset-root',required=True)
    ap.add_argument('--models-root',required=True)
    ap.add_argument('--output-dir',required=True)
    ap.add_argument('--batch-size',type=int,default=32)
    a=ap.parse_args()
    root=Path(a.dataset_root); models=Path(a.models_root); out=Path(a.output_dir);out.mkdir(parents=True,exist_ok=True)
    images=[]
    for cls in sorted(p for p in root.iterdir() if p.is_dir()):
        for p in sorted(cls.glob('*.jpg')): images.append((p,cls.name))
    results=[]; summary={'dataset_images':len(images),'models':{},'limitations':[
        'Exploratory inference only; no model weights were updated.',
        'Portela labels are visible-symptom labels without laboratory confirmation, according to the dataset paper.',
        'No per-image vineyard/site IDs are available; this is not a vineyard-disjoint test.',
        'ImageNet normalization and 160x160 bilinear resize reproduce the model manifest contract approximately; browser canvas interpolation can differ slightly.',
        'Class mappings marked related_generic or related_disease_complex are not exact label equivalence and must not be scored as exact accuracy.'
    ]}
    for model_id,cfg in MODELS.items():
        d=models/cfg['dir']; manifest=json.load(open(d/'manifest.json')); labels=json.load(open(d/'labels.json'))
        session=ort.InferenceSession(str(d/'model.onnx'),providers=['CPUExecutionProvider'])
        input_name=session.get_inputs()[0].name; output_name=session.get_outputs()[0].name; size=int(manifest['inputSize'])
        model_rows=[]; per_class=collections.defaultdict(list)
        for start in range(0,len(images),a.batch_size):
            chunk=images[start:start+a.batch_size]
            batch=np.stack([preprocess(p,size) for p,_ in chunk]).astype(np.float32)
            logits=session.run([output_name],{input_name:batch})[0]
            for (path,true_label),logit in zip(chunk,logits):
                probs=softmax(logit); order=np.argsort(probs)[::-1]
                pred_idx=int(order[0]); pred=labels[pred_idx]['id']; top1=float(probs[pred_idx]); top2=float(probs[int(order[1])]) if len(order)>1 else 0.0
                entropy=float(-np.sum(probs*np.log(np.maximum(probs,1e-12))))
                mapped,kind=cfg['label_map'][true_label]
                row={'model_id':model_id,'image_path':str(path.relative_to(root)),'source_label':true_label,'predicted_label':pred,
                     'top1_probability':top1,'top2_probability':top2,'margin':top1-top2,'entropy':entropy,
                     'comparison_target':mapped or '', 'comparison_type':kind,
                     'top2_label':labels[int(order[1])]['id'] if len(order)>1 else ''}
                for i,label in enumerate(labels): row[f'prob_{label["id"]}']=float(probs[i])
                model_rows.append(row); per_class[true_label].append(row)
        results.extend(model_rows)
        per_summary={}
        for cls,rs in sorted(per_class.items()):
            mapped,kind=cfg['label_map'][cls]
            per_summary[cls]={'n':len(rs),'top1_distribution':dict(collections.Counter(x['predicted_label'] for x in rs)),
                              'mean_top1_probability':float(np.mean([x['top1_probability'] for x in rs])),
                              'median_top1_probability':float(np.median([x['top1_probability'] for x in rs])),
                              'mean_margin':float(np.mean([x['margin'] for x in rs])),
                              'comparison_target':mapped,'comparison_type':kind,
                              'exploratory_top1_match_rate':(sum(x['predicted_label']==mapped for x in rs)/len(rs) if mapped else None)}
        summary['models'][model_id]={'labels':[x['id'] for x in labels],'input_size':size,'per_source_class':per_summary,
                                     'overall_prediction_distribution':dict(collections.Counter(x['predicted_label'] for x in model_rows)),
                                     'n_inferred':len(model_rows)}
    fields=list(dict.fromkeys(k for row in results for k in row.keys()))
    with open(out/'portela-onnx-predictions.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,lineterminator='\n');w.writeheader();w.writerows(results)
    json.dump(summary,open(out/'portela-onnx-evaluation-summary.json','w'),indent=2)
    print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
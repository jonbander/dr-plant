# 29 — GVLiD grape pilot v1 semi-blind evaluation results (2026-12-11)

## Executive result

The 20-case grapevine image-only pilot was completed before opening its answer key. It produced:

- **Top-1 reference-label match: 11/20 (55.0%)**
- **Top-3 reference-label inclusion: 14/20 (70.0%)**
- **Macro recall / balanced accuracy: 0.55**
- **Macro F1: 0.497 (~0.50)**
- **Two explicit abstention flags (10%); answered-only top-1 accuracy 10/18 (55.6%).**
- Among the six predictions with confidence ≥60%, five matched the reference (83.3%), but this is a small sample and one wrong call was made at 65% confidence.

## Per-class results

| Source reference class | Top-1 matches | Top-3 hits | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|
| Healthy | 3/5 | 3/5 | 0.375 | 0.600 | 0.462 |
| Black Rot | 4/5 | 5/5 | 0.800 | 0.800 | 0.800 |
| Esca | 4/5 | 5/5 | 0.667 | 0.800 | 0.727 |
| Leaf Blight | 0/5 | 1/5 | 0.000 | 0.000 | 0.000 |

Confusion matrix (actual rows; predicted columns):

| Actual \ Predicted | Healthy | Black Rot | Esca | Leaf Blight |
|---|---:|---:|---:|---:|
| Healthy | 3 | 0 | 1 | 1 |
| Black Rot | 1 | 4 | 0 | 0 |
| Esca | 0 | 1 | 4 | 0 |
| Leaf Blight | 4 | 0 | 1 | 0 |

## Failure analysis

The principal failure was **Leaf Blight versus Healthy**: no Leaf Blight case was top-1, and four of five were called Healthy. Top-3 only captured one of five. Healthy was over-predicted (eight top-1 guesses versus five reference cases). Black Rot and Esca were each matched 4/5 in this sample; this is not proof of causal pathogen diagnosis.

One false confident call (≥60%) was GVLID-F12B9868: Esca predicted at 65%, reference Healthy. Two images were flagged for abstention due to visibility; one reference was Healthy and the other Leaf Blight.

## Evaluation boundary

This is a **semi-blind exploratory image-label match**, not a fully independent blind Gold test. The label mapping remained sealed until the response batch, but the dataset identity and source class set were known from the earlier conversation. The source's labels are expert visual categories; per-case lab confirmation is not reported. The 20 cases are from one source and one region, not a Syrian/Mediterranean field-validation set.

The case pack is now unlocked and becomes development/reference material. A new test must use a fresh unseen case set, avoid source/class leakage into the prompt, group cases independently, and preferably use expert-/lab-confirmed Gold references. The 80-case four-crop target (20/crop) remains incomplete; walnut Xaj and *Ophiognomonia leptostyla* coverage remains a material gap.

Detailed per-case guesses and key are available in the case-pack branch:
- Predictions: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-grape-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/grape-pilot-v1/results/first_semi_blind_run_predictions.csv
- Answer key: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-grape-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/grape-pilot-v1/results/answer_key_public.csv
- Scorecard: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-grape-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/grape-pilot-v1/results/scorecard.md

No model, runtime, code, weights, training or integration changes were made.

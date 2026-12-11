# 32 — Lemon pilot v1 semi-blind evaluation results (2026-12-11)

## Summary

- **Top-1 reference-label match: 8/20 (40.0%)**
- **Top-3 reference-label inclusion: 12/20 (60.0%)**
- **Macro recall: 0.370**
- **Macro precision: 0.472**
- **Macro F1: 0.399**
- Four explicit abstention flags (20%); answered-only top-1 accuracy: 7/16 (43.75%).
- Among ten predictions with confidence ≥60%, five matched the reference (50.0%).

## Per-class metrics

| Reference class | Cases | Top-1 matches | Top-3 hits | Precision | Recall | F1 |
|---|---:|---:|---:|---:|---:|---:|
| Anthracnose | 2 | 1/2 | 2/2 | 1.000 | 0.500 | 0.667 |
| Bacterial Blight | 3 | 1/3 | 1/3 | 0.500 | 0.333 | 0.400 |
| Citrus Canker | 2 | 0/2 | 0/2 | 0.000 | 0.000 | 0.000 |
| Curl Virus | 2 | 1/2 | 2/2 | 0.500 | 0.500 | 0.500 |
| Deficiency Leaf | 2 | 0/2 | 0/2 | 0.000 | 0.000 | 0.000 |
| Dry Leaf | 3 | 3/3 | 3/3 | 0.750 | 1.000 | 0.857 |
| Healthy Leaf | 2 | 1/2 | 2/2 | 1.000 | 0.500 | 0.667 |
| Sooty Mould | 2 | 1/2 | 2/2 | 0.500 | 0.500 | 0.500 |
| Spider Mites | 2 | 0/2 | 0/2 | 0.000 | 0.000 | 0.000 |

## Main error patterns

- Strongest class in this sample: **Dry Leaf (3/3 top-1)**.
- No top-1 matches for **Citrus Canker, Deficiency Leaf, or Spider Mites** (0/2 each); these classes were visually confused with other categories.
- Deficiency Leaf was over-predicted (four top-1 guesses but zero reference matches).
- Case LEMON-67337265 was called “Citrus Leafminer” (outside the source categories); its reference was Curl Virus, which was present at top-2. This may reflect an out-of-set visual feature or label ambiguity; it is not by itself proof the reference is wrong.
- The four abstentions were all low-confidence cases. Only one abstained case had the correct top-1 reference guess; three did not match.

## Interpretation

This is a **semi-blind image-label matching pilot**, not a fully independent Gold diagnostic test. The dataset and source class set were known in-session before the response batch, while case-to-label mappings remained sealed until predictions were submitted. The reference labels are expert-assisted visual categories; case-specific lab confirmation is not stated. The sample is only 20 images from one source and one collection region, with no tree/orchard grouping.

The result (40% top-1, 60% top-3, macro F1 ≈0.40) is weak and does not support expert-like citrus diagnosis. It is useful as a failure-finding baseline. The case pack is unlocked development/reference material; the next test should use a fresh set, preferably a qPCR-confirmed HLB subset (CitrusUAT) or a qualified natural-field source, with labels and evidence grades pre-registered.

Detailed predictions and reference key are published in the case-pack branch:
- Predictions: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-lemon-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/lemon-pilot-v1/results/first_semi_blind_run_predictions.csv
- Answer key: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-lemon-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/lemon-pilot-v1/results/answer_key_public.csv
- Scorecard: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-lemon-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/lemon-pilot-v1/results/scorecard.md

No model, runtime, code, weights, training or integration changes were made.


## Reference-label ontology addendum — subsequent source review (dossier 37)

The dataset paper itself explicitly notes that Citrus Canker and Bacterial Blight look very similar and labeling was difficult. It defines “Curl Virus” broadly to include nonviral causes of curling, “Deficiency Leaf” as a multi-nutrient umbrella, and “Dry Leaf” with a generic dried-leaf/culinary description. “Spider Mites” is not species-specific. The two Xanthomonas labels lack pathovar-specific or case-level laboratory evidence.

This does not erase the 40% top-1 result; it changes its interpretation: it is a match to expert-assisted visual folder labels with significant ontology ambiguity, not a validated causal-diagnosis score. Dossier 37 provides the detailed morphology and lab-confirmation boundaries. The pilot is not retested after this knowledge update.

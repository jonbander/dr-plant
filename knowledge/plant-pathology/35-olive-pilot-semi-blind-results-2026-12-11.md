# 35 — Olive pilot v1 semi-blind evaluation results (2026-12-11)

## Summary

- **Top-1 reference-label match: 9/20 (45.0%)**
- Macro precision: **0.431**
- Macro recall: **0.452**
- Macro F1: **0.422**
- Two low-confidence abstention flags (10%); accuracy among non-flagged cases: 7/18 (38.9%).
- Among 12 top-1 predictions with confidence ≥60%, five matched (41.7%).
- Nominal top-3 inclusion was 20/20, but **not informative**: all three source classes were listed in every differential because the class set was known in-session. Do not use this as a top-3 success claim.

## Per-class metrics

| Reference class | Cases | Top-1 matches | Precision | Recall | F1 | Top-1 guesses |
|---|---:|---:|---:|---:|---:|---:|
| *Aculus olearius* | 6 | 3/6 | 0.333 | 0.500 | 0.400 | 9 |
| Healthy | 7 | 1/7 | 0.333 | 0.143 | 0.200 | 3 |
| Olive Peacock Spot | 7 | 5/7 | 0.625 | 0.714 | 0.667 | 8 |

## Confusion matrix

Rows = reference label; columns = top-1 prediction.

| Actual \ Predicted | *Aculus olearius* | Healthy | Olive Peacock Spot |
|---|---:|---:|---:|
| *Aculus olearius* | 3 | 1 | 2 |
| Healthy | 5 | 1 | 1 |
| Olive Peacock Spot | 1 | 1 | 5 |

## Main error pattern

- **Olive Peacock Spot** was the strongest source category (5/7 top-1).
- **Healthy** recognition was poor (1/7 top-1); five healthy references were called *Aculus olearius*.
- *Aculus olearius* was over-predicted (nine top-1 guesses versus six references), while Healthy was under-predicted (three guesses versus seven references).
- The two cases flagged as low-confidence had top-1 guesses that matched the reference; confidence/abstention behavior was not well calibrated.

## Interpretation

This is a 20-case **semi-blind image-label matching pilot**, not a fully independent Gold diagnostic test. Dataset identity and source class set were known in-session; only case-to-label mapping remained sealed. Images are detached leaves on a controlled light background, labels are engineer-reviewed visual classes, and there is no per-case lab confirmation. The source class scope is only Healthy, *Aculus olearius* and peacock spot; it does not test cercosporiosis, Xylella-associated scorch, drought/heat or the full olive differential.

**Conclusion:** 45% top-1 and macro F1≈0.42 is weak for broad olive diagnosis. The result exposes a substantial Healthy-vs-Aculus confusion. The pack is unlocked development/reference material; a future test must use new unseen cases and a broader differential with independent evidence.

Case-pack artifacts:
- Predictions: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-olive-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/olive-pilot-v1/results/first_semi_blind_run_predictions.csv
- Answer key: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-olive-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/olive-pilot-v1/results/answer_key_public.csv
- Scorecard: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-olive-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/olive-pilot-v1/results/scorecard.md

No model/runtime/code/weights/training or integration changes were made.


## Reference-label taxonomy and leaf-surface addendum — subsequent review (dossier 38)

Five of seven Healthy references were top-1 called the source “Aculus olearius” class. Direct image review suggests several show the naturally silvery lower surface of mature olive leaves, which is covered by peltate trichomes. This is a plausible visual confounder, not a confirmed explanation for every case.

The Benaki Phytopathological Institute's Greek eriophyid review reports *Aculus olearius* on inflorescences/young fruit in its regional observations, while other olive eriophyids have documented leaf symptoms. Therefore the Turkish dataset's species-specific label is not independently verified by specimen/microscopy. The result remains 45% top-1 agreement with the source visual labels; it is not a validated species-diagnosis score and has not been retested after knowledge review. Dossier 38 documents the morphology and evidence boundaries.

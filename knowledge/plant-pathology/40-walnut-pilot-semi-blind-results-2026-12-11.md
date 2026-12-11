# 40 — Walnut pilot v1 semi-blind evaluation results (2026-12-11)

## Summary

- **Top-1 reference-label match: 17/20 (85.0%)**
- Top-3 reference-label inclusion: 20/20 (100%; class set was known in-session, so interpret cautiously)
- Macro precision: **0.887**
- Macro recall: **0.850**
- Macro F1: **0.845**
- Two low-confidence abstention flags (10%); both top-1 guesses matched the reference.
- Accuracy among non-flagged cases: 15/18 (83.3%).
- Among 18 top-1 predictions with confidence ≥60%, 15 matched (83.3%).

## Per-class metrics

| Reference class | Cases | Top-1 matches | Precision | Recall | F1 | Top-1 guesses |
|---|---:|---:|---:|---:|---:|---:|
| *Eriophyes tristriatus* (walnut blister mite) | 5 | 4/5 | 1.000 | 0.800 | 0.889 | 4 |
| Healthy | 5 | 3/5 | 1.000 | 0.600 | 0.750 | 3 |
| *Macrophomina phaseolina* source label (charcoal-rot/necrosis category) | 5 | 5/5 | 0.833 | 1.000 | 0.909 | 6 |
| *Stephanitis pyri* (pear lace bug) | 5 | 5/5 | 0.714 | 1.000 | 0.833 | 7 |

## Confusion matrix

Rows = reference label; columns = top-1 prediction.

| Actual \ Predicted | *Eriophyes tristriatus* | Healthy | *Macrophomina phaseolina* | *Stephanitis pyri* |
|---|---:|---:|---:|---:|
| *Eriophyes tristriatus* | 4 | 0 | 1 | 0 |
| Healthy | 0 | 3 | 0 | 2 |
| *Macrophomina phaseolina* | 0 | 0 | 5 | 0 |
| *Stephanitis pyri* | 0 | 0 | 0 | 5 |

## Main error pattern

- All five source *Macrophomina phaseolina* and all five *Stephanitis pyri* cases matched top-1.
- One *Eriophyes tristriatus* reference (WALNUT-F589435E) was called *Macrophomina phaseolina*; the visible lesion morphology overlapped with the source necrosis category.
- Two Healthy references (WALNUT-7D6928D2 and WALNUT-9B8D2449) were called *Stephanitis pyri* due to stippling-like texture.
- Both low-confidence flags were top-1 correct; confidence behavior is not fully calibrated.

## Interpretation and limits

This is a 20-case **semi-blind image-label match**, not a fully independent Gold diagnostic test. Dataset identity and four source classes were known in-session; only case-to-label mapping remained sealed. The source record reports natural outdoor orchard images and expert visual labels by certified agricultural extension specialists, but no case-specific laboratory confirmation or tree/orchard grouping. The *Macrophomina phaseolina* source label is treated as a visual reference category; organism-specific causal status is not assumed.

The dataset contained 51 exact duplicate groups across class folders (all cross-class conflicts); all duplicate-group members were excluded from the selected sample. The selected pack was exact-hash and pHash screened.

**Conclusion:** 85% top-1 and macro F1≈0.845 is a strong pilot result only within this narrow four-category walnut leaf pest/necrosis set. It does **not** test Xaj bacterial blight, *Ophiognomonia leptostyla* brown spot or the full walnut differential. The pack is unlocked development/reference material; a future test requires new cases and stronger independent evidence.

Case-pack artifacts:
- Predictions: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-walnut-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/walnut-pilot-v1/results/first_semi_blind_run_predictions.csv
- Answer key: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-walnut-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/walnut-pilot-v1/results/answer_key_public.csv
- Scorecard: https://github.com/jonbander/dr-plant/blob/knowledge/blind-cases-walnut-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/walnut-pilot-v1/results/scorecard.md

No model/runtime/code/weights/training or integration changes were made.


## Core walnut differential addendum — subsequent source review (dossier 42)

The 85% result is limited to four source visual categories. The next high-priority walnut differential is Xaj bacterial blight versus *Ophiognomonia leptostyla* brown leaf spot and other fungi; dossier 42 documents why visual necrosis alone is not causal confirmation and why no qualified open case-level field image set is currently admitted for these diseases. No retest was run.

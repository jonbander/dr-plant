# Walnut pilot v1 — first semi-blind visual run scorecard

**Run date:** 2026-12-11  
**Status:** Completed; answer key unlocked. This pack is development/reference material, not a fresh blind test.  
**Mode:** Semi-blind. Dataset identity and four source class names were known in-session; the case-to-label mapping was withheld until the 20 responses were submitted.

## Result summary

| Metric | Result |
|---|---:|
| Cases | 20 (five cases per each of four source categories) |
| Top-1 reference-label match | **17/20 = 85.0%** |
| Top-3 reference-label inclusion | **20/20 = 100%** (closed-set class list known; interpret cautiously) |
| Macro precision | 0.887 |
| Macro recall | 0.850 |
| Macro F1 | 0.845 |
| Explicit low-confidence abstention flags | 2/20 (10%); both top-1 guesses matched the reference |
| Accuracy among non-flagged cases | 15/18 = 83.3% |
| Top-1 matches among calls with confidence ≥60% | 15/18 = 83.3% |

## Per-class metrics

| Reference class | Cases | Top-1 matches | Precision | Recall | F1 | Top-1 predictions |
|---|---:|---:|---:|---:|---:|---:|
| *Eriophyes tristriatus* (walnut blister mite) | 5 | 4/5 | 1.000 | 0.800 | 0.889 | 4 |
| Healthy | 5 | 3/5 | 1.000 | 0.600 | 0.750 | 3 |
| *Macrophomina phaseolina* source label (charcoal-rot/necrosis category) | 5 | 5/5 | 0.833 | 1.000 | 0.909 | 6 |
| *Stephanitis pyri* (pear lace bug) | 5 | 5/5 | 0.714 | 1.000 | 0.833 | 7 |

## Confusion matrix

Rows = reference label; columns = top-1 prediction. Full CSV is included as `confusion_matrix.csv`.

| Actual \ Predicted | *Eriophyes tristriatus* | Healthy | *Macrophomina phaseolina* | *Stephanitis pyri* |
|---|---:|---:|---:|---:|
| *Eriophyes tristriatus* | 4 | 0 | 1 | 0 |
| Healthy | 0 | 3 | 0 | 2 |
| *Macrophomina phaseolina* | 0 | 0 | 5 | 0 |
| *Stephanitis pyri* | 0 | 0 | 0 | 5 |

## Main error pattern

- All five source *Macrophomina phaseolina* and all five *Stephanitis pyri* cases matched top-1.
- One *Eriophyes tristriatus* reference (WALNUT-F589435E) was called *Macrophomina phaseolina*; lesion morphology overlapped with a necrosis category.
- Two Healthy references (WALNUT-7D6928D2 and WALNUT-9B8D2449) were called *Stephanitis pyri* due to visible stippling-like texture.
- The two low-confidence flags were top-1 correct; confidence behavior is not fully calibrated.

## Interpretation and limits

This is a 20-case **semi-blind image-label match**, not a fully independent Gold diagnostic test. Dataset identity and the four-class set were known in-session; only case-to-label mapping remained sealed. The source dataset describes natural outdoor orchard images and expert visual labels by certified agricultural extension specialists, but no case-specific laboratory confirmation or tree/orchard grouping is provided. The source dataset's *Macrophomina phaseolina* label is treated as a visual reference category; organism-specific causal status is not assumed.

The source metadata contained 51 exact duplicate groups across class folders (all cross-class conflicts); all duplicate-group members were excluded from the selected pack. The 20 selected cases have no exact or pHash near duplicates.

**Conclusion:** 85% top-1 and macro F1≈0.845 is a strong pilot result only within this narrow four-category walnut leaf pest/necrosis set. It does **not** test the main walnut pathogen differential, especially Xaj bacterial blight and *Ophiognomonia leptostyla* brown spot. The pack is unlocked development/reference material; a future test requires new cases and stronger independent evidence.

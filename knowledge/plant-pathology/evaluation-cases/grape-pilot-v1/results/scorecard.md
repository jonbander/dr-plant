# Grapevine pilot v1 — first semi-blind visual run scorecard

**Run date:** 2026-12-11  
**Status:** Completed; answer key unlocked. This pack is development/reference material, not a fresh blind test.  
**Mode:** Semi-blind. Dataset identity and four source categories were known in-session; case-to-label mapping was withheld until the 20 responses were submitted.

## Result summary

| Metric | Result |
|---|---:|
| Cases | 20 (five cases per each of four source categories) |
| Top-1 reference-label match | **11/20 = 55.0%** |
| Top-3 reference-label inclusion | **14/20 = 70.0%** |
| Macro precision | 0.460 |
| Macro recall | 0.550 |
| Macro F1 | 0.497 |
| Explicit low-confidence abstention flags | 2/20 (10%); one top-1 correct and one incorrect |
| Accuracy among non-flagged cases | 10/18 = 55.6% |
| Top-1 matches among calls with confidence ≥60% | 5/6 = 83.3% |

## Per-class metrics

| Reference class | Cases | Top-1 matches | Precision | Recall | F1 | Top-1 guesses | Top-3 hits |
|---|---:|---:|---:|---:|---:|---:|---:|
| Black Rot | 5 | 4/5 | 0.800 | 0.800 | 0.800 | 5 | 5/5 |
| Esca | 5 | 4/5 | 0.667 | 0.800 | 0.727 | 6 | 5/5 |
| Healthy | 5 | 3/5 | 0.375 | 0.600 | 0.462 | 8 | 3/5 |
| Leaf Blight | 5 | 0/5 | 0.000 | 0.000 | 0.000 | 1 | 1/5 |

## Confusion matrix

Rows = reference label; columns = top-1 prediction. Full CSV is included as `confusion_matrix.csv`.

| Actual \ Predicted | Black Rot | Esca | Healthy | Leaf Blight |
|---|---:|---:|---:|---:|
| Black Rot | 4 | 0 | 1 | 0 |
| Esca | 1 | 4 | 0 | 0 |
| Healthy | 0 | 1 | 3 | 1 |
| Leaf Blight | 0 | 1 | 4 | 0 |

## Main error pattern

- **Leaf Blight was completely missed (0/5 top-1)**: four references were called Healthy and one was called Esca. Direct inspection of the selected field images shows several leaves with no obvious distinctive lesions at the presented scale. This is a visual observation, not proof the expert reference label is wrong.
- **Healthy was over-predicted** (eight top-1 guesses vs five references), while Leaf Blight was almost never predicted (one guess vs five references).
- Black Rot and Esca each matched top-1 in four of five cases.
- The two low-confidence flags were: one correct Healthy case and one incorrect Leaf Blight case.

## Source-label ontology and interpretation limits

The GVLiD Scientific Data paper (DOI 10.1038/s41597-026-07431-9) describes labels assigned by an experienced viticulture expert and reports high inter-/intra-rater agreement on a subset, but no case-specific laboratory confirmation. Its annotation procedure emphasizes lesion type (necrotic spots, rotting margins, melanose), lesion distribution and secondary symptoms; it does not provide a pathogen-specific causal definition for the **Leaf Blight** folder label. Therefore Leaf Blight should be treated as an expert visual category/syndrome, not a confirmed pathogen diagnosis. The pack also includes in-situ and ex-situ imagery, with per-case capture context withheld/unavailable.

This is a 20-case **semi-blind image-label match**, not an independent Gold or Syrian/Mediterranean field validation. Source identity and class set were known in-session. The dataset is from vineyards in Maharashtra, India; the source metadata has known date/class-count discrepancies documented in the main knowledge branch. The pack is unlocked development material; no retest has been run after knowledge review.

**Conclusion:** top-1 55%, macro F1≈0.50 is weak-to-moderate within the source visual categories. The complete Leaf Blight failure and Healthy overprediction are the primary knowledge gaps. A new test must use unseen cases, a clearly defined differential and independently defensible references.

# Lemon pilot v1 — first semi-blind visual run scorecard

**Run date:** 2026-12-11  
**Status:** Completed; answer key unlocked. This pack is development/reference material, not a fresh blind test.  
**Mode:** Semi-blind. The case-to-label mapping was withheld until the 20 predictions were submitted, but dataset identity and source class set were known in the earlier conversation. A future fully blind run needs a fresh pack in a new conversation with no dataset identity or class list available.

## Result summary

| Metric | Result |
|---|---:|
| Cases | 20 (nine source categories; two per category plus two extra randomly selected cases) |
| Top-1 reference-label match | **8/20 = 40.0%** |
| Top-3 reference-label inclusion | **12/20 = 60.0%** |
| Macro recall | 0.370 |
| Macro precision | 0.472 |
| Macro F1 | 0.399 |
| Explicit abstention flags | 4/20 (20%) |
| Accuracy among non-abstained cases | 7/16 = 43.75% |
| Top-1 matches among calls with confidence ≥60% | 5/10 (50%) |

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

## Confusion matrix

Rows = reference label; columns = top-1 prediction. Full CSV is included as `confusion_matrix.csv`.

| Actual \ Predicted | Anthracnose | Bacterial Blight | Citrus Canker | Curl Virus | Deficiency Leaf | Dry Leaf | Healthy Leaf | Sooty Mould | Spider Mites |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Anthracnose | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Bacterial Blight | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| Citrus Canker | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Curl Virus | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Deficiency Leaf | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| Dry Leaf | 0 | 0 | 0 | 0 | 0 | 3 | 0 | 0 | 0 |
| Healthy Leaf | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| Sooty Mould | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 |
| Spider Mites | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |

## Main error pattern

- **Dry Leaf** was the strongest source class in this sample (3/3 top-1).
- There were no top-1 matches for **Citrus Canker, Deficiency Leaf, or Spider Mites** (0/2 each).
- Deficiency Leaf was over-predicted (four top-1 guesses, zero reference matches).
- LEMON-67337265 was called “Citrus Leafminer” (outside the source classes); its reference was Curl Virus, which was present at top-2. This may be an out-of-set visual feature or label ambiguity; it does not by itself prove the reference label wrong.
- Four cases were flagged for abstention; one had a correct top-1 reference guess, three did not.

## Reference-label ontology caveat from subsequent review (dossier 37)

The dataset paper explicitly states that Citrus Canker and Bacterial Blight look very similar and that labeling was difficult. Its Bacterial Blight class uses broad *Xanthomonas axonopodis* nomenclature while Citrus Canker is described as *Xanthomonas*; pathovar-specific or case-level lab evidence is not given. The paper also defines Curl Virus broadly to include nonviral curling causes, Deficiency Leaf as a multi-nutrient umbrella, Dry Leaf with a generic dried-leaf/culinary description, and Spider Mites without species identification. These are expert-assisted visual folder labels, not uniformly causal diagnoses. This weakens label reliability; it does not erase the pilot's 40% top-1 result and the pack has not been retested after knowledge updates.

Detailed differential and confirmation boundaries: https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/37-citrus-pilot-error-driven-diagnostic-ontology-and-differential-closure-2026-12-11.md

## Interpretation and limits

This is a 20-case **semi-blind image-label match**, not a fully independent Gold diagnostic test. Dataset identity and category set were known in-session before the prediction batch; only case-to-label mapping remained sealed. The labels are expert-assisted visual categories, not case-specific laboratory-confirmed causes. The sample is small, from one source/region, and lacks tree/orchard grouping. The original source archive also contained two exact duplicate groups, one cross-class label conflict; these were excluded from the selected case pool.

**Conclusion:** top-1 40%, top-3 60%, macro F1≈0.40 is weak and does not support expert-like citrus diagnosis. The case pack is unlocked development/reference material. A future test should use a fresh unseen set, preferably a qPCR-confirmed HLB subset or a qualified natural-field source, and an independent custodian.

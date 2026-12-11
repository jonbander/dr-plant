# Olive pilot v1 — first semi-blind visual run scorecard

**Run date:** 2026-12-11  
**Status:** Completed; answer key unlocked. This pack is development/reference material, not a fresh blind test.  
**Mode:** Semi-blind. The case-to-label mapping was withheld until the 20 predictions were submitted, but the dataset identity and source class set were known in the earlier conversation.

## Result summary

| Metric | Result |
|---|---:|
| Cases | 20 (three source classes; six per class plus two extra cases) |
| Top-1 reference-label match | **9/20 = 45.0%** |
| Macro precision | 0.431 |
| Macro recall | 0.452 |
| Macro F1 | 0.422 |
| Explicit low-confidence abstention flags | 2/20 (10%) |
| Accuracy among non-flagged cases | 7/18 = 38.9% |
| Top-1 matches among calls with confidence ≥60% | 5/12 (41.7%) |
| Nominal top-3 inclusion | 20/20, **not informative**: all three source classes were enumerated in every differential because the class set was known in-session. Do not treat this as a top-3 success metric.

## Per-class metrics

| Reference class | Cases | Top-1 matches | Precision | Recall | F1 | Top-1 predictions |
|---|---:|---:|---:|---:|---:|---:|
| *Aculus olearius* | 6 | 3/6 | 0.333 | 0.500 | 0.400 | 9 |
| Healthy | 7 | 1/7 | 0.333 | 0.143 | 0.200 | 3 |
| Olive Peacock Spot | 7 | 5/7 | 0.625 | 0.714 | 0.667 | 8 |

## Confusion matrix

Rows = reference label; columns = top-1 prediction. Full CSV is included as `confusion_matrix.csv`.

| Actual \ Predicted | *Aculus olearius* | Healthy | Olive Peacock Spot |
|---|---:|---:|---:|
| *Aculus olearius* | 3 | 1 | 2 |
| Healthy | 5 | 1 | 1 |
| Olive Peacock Spot | 1 | 1 | 5 |

## Main error pattern

- **Olive Peacock Spot** was the strongest class in this sample (5/7 top-1).
- **Healthy** was poorly recognized (1/7 top-1); five healthy references were top-1 called *Aculus olearius*. The model over-predicted Aculus (9 guesses vs 6 reference cases) and under-predicted Healthy (3 guesses vs 7 references).
- Two low-confidence cases were flagged for abstention; both top-1 guesses matched the reference label, while confidence/abstention behavior was inconsistent.

## Reference-label taxonomy and leaf-surface caveat from subsequent review (dossier 38)

Five of seven Healthy references were top-1 called the source “Aculus olearius” class. Direct image review suggests several show the naturally silvery lower surface of mature olive leaves, which is covered by peltate trichomes; this is a plausible visual confounder, not a proven explanation for every case. The selected images lacked leaf-side metadata.

A Benaki Phytopathological Institute regional Greek eriophyid review reports *Aculus olearius* on inflorescences/young fruit in its observations, while other olive eriophyids have documented leaf symptoms. This makes the dataset's species-specific label unverified for leaf-only images without specimen/microscopy; it does not prove the Turkish source labels false. The result remains 45% top-1 agreement with source visual labels, not a species-confirmed diagnostic score. The pack has not been retested after this knowledge review.

Detailed review: https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/38-olive-pilot-error-driven-mite-taxonomy-and-leaf-surface-differential-2026-12-11.md

## Interpretation and limits

This is a 20-case **semi-blind image-label matching pilot**, not a fully independent Gold diagnostic test. Dataset identity and source category set were known in-session; only case-to-label mapping remained sealed. Images are detached leaves on a controlled light background, not in-situ canopy scenes. Labels were assigned by an agricultural engineer with subject-matter expertise according to the source paper, but no case-specific laboratory confirmation is stated. The sample contains only three source classes and does not test cercosporiosis, Xylella-associated scorch, abiotic stress or the full olive differential.

The full source archive contained 84 exact duplicate groups (within-class only), including train/test leakage; all duplicate-group members were excluded from the selected sample. The 20 selected cases have no exact or pHash near duplicates.

**Conclusion:** top-1 45%, macro F1≈0.42 is weak for broad olive diagnosis. It supports only limited recognition of the source visual categories, especially Peacock Spot, and exposes a major Healthy-vs-Aculus confusion. The pack is unlocked development/reference material; a fresh test requires new unseen cases and a broader differential with independent evidence.

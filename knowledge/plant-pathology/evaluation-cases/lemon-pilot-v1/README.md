# Lemon pilot blind-case pack v1

**Qualification:** Silver exploratory image-only reasoning. The source describes orchard collection under agricultural expert guidance, but the exact capture background and per-case lab confirmation are not documented. This is not a Gold benchmark or regional field validation.

## Contents

- `images/`: 20 anonymized original images (no augmentation), re-encoded to remove embedded EXIF and assigned opaque case IDs.
- `sheets/`: four contact sheets, five cases per sheet, with opaque IDs only.
- `public_manifest.json`: non-answer-revealing context; no class labels or source filenames.
- `blind_run_prompt.md`: standardized prompt for a blind visual batch.
- `results/answer_key_public.csv`: reference labels published after the first prediction batch. The pack is now unlocked and must not be reused as a fresh blind test.
- `results/first_semi_blind_run_predictions.csv`: submitted guesses and confidence before key opening.
- `results/confusion_matrix.csv` and `results/scorecard.md`: evaluation metrics and error analysis.

## Blind run

The first semi-blind run is complete. Since the key is now public, this v1 pack is development/reference material. A future fair run needs a new case pack and fresh conversation with no dataset identity or answer key available.

## Source and attribution

Original (non-augmented) images are from **Comprehensive Lemon Leaf Disease Dataset for Advanced Detection and Sustainable Agriculture**, Mendeley Data v1, DOI [10.17632/44nrn4593f.1](https://doi.org/10.17632/44nrn4593f.1), dataset record license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dataset article: Siam et al., “A comprehensive image dataset for the identification of lemon leaf diseases and computer vision applications,” *Data in Brief* 58 (2024), 111244, [DOI 10.1016/j.dib.2024.111244](https://doi.org/10.1016/j.dib.2024.111244).

The source describes 1,354 original 1000×1000 JPG images collected from orchard locations in Charpolisha, Jamalpur, Bangladesh, July–September 2024 under agricultural expert guidance. The augmented 9,000-image set was not used. The full original archive audit found two exact-duplicate groups, including one cross-class conflict; all duplicate members were excluded from the case selection. The selected 20 cases have no exact duplicates and no pHash pairs at distance ≤8.

## Case-unit and interpretation limits

The selected cases are image/leaf units; no tree/orchard IDs are present. Labels were prepared with agricultural expert assistance, but case-specific laboratory confirmation is not stated. The source paper does not specify exact per-image capture backgrounds. Scores must be reported as agreement with the dataset's visual reference labels, not proven pathogen identification or Syrian/Mediterranean validation.

## Label ontology caveat

The source data paper itself notes that Citrus Canker and Bacterial Blight look very similar and that labels were difficult; some source classes are broad visual syndromes rather than case-specific lab diagnoses. The post-test knowledge review is documented here: https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/37-citrus-pilot-error-driven-diagnostic-ontology-and-differential-closure-2026-12-11.md

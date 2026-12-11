# Olive pilot blind-case pack v1

**Qualification:** Silver exploratory image-label matching. The source reports collection in Denizli, Turkey, and an agricultural engineer with subject-matter expertise assigned the source categories. The selected images show detached leaves on a controlled light background, not in-situ canopy scenes. No case-specific laboratory confirmation or tree/orchard grouping is provided. This is not a Gold benchmark and does not cover the full olive leaf differential (e.g., cercosporiosis, Xylella-associated scorch or abiotic stress).

## Contents

- `images/`: 20 anonymized 800×600 JPG images, re-encoded to remove metadata and assigned opaque case IDs.
- `sheets/`: four contact sheets, five cases per sheet, with opaque IDs only.
- `public_manifest.json`: non-answer-revealing context; no source class names, filenames or folder paths.
- `blind_run_prompt.md`: standardized open differential prompt.
- `results/answer_key_public.csv`: reference labels published after the first prediction batch. This pack is now unlocked and must not be reused as a fresh blind test.
- `results/first_semi_blind_run_predictions.csv`: submitted guesses and confidence before key opening.
- `results/confusion_matrix.csv` and `results/scorecard.md`: metrics and error analysis.

## Blind run

The first semi-blind run is complete. Since the key is now public, this v1 pack is development/reference material. A future fair run needs a new pack and fresh conversation with no dataset identity or answer key available.

## Source and attribution

Dataset: **Olive Leaf Image Dataset** by MD HABUL BASher Saikat, Kaggle, [CC0: Public Domain](https://creativecommons.org/publicdomain/zero/1.0/): https://www.kaggle.com/datasets/habibulbasher01644/olive-leaf-image-dataset . The Khaos/UMA catalog record also declares CC0: https://khaos.uma.es/isidros-opendata/dataset/enfermedades-hoja-de-olivo . The original GitHub source repository is https://github.com/sinanuguz/CNN_olive_dataset .

Alshammari et al. (2022), *Olive Disease Classification Based on Vision Transformer and CNN Models*, DOI [10.1155/2022/3998193](https://doi.org/10.1155/2022/3998193), states that an agricultural engineer with subject-matter expertise categorized 3,400 leaves into healthy, *Aculus olearius*, and olive peacock spot. Kaggle record describes the images as collected from Denizli, Turkey during spring and summer. Dataset record and Khaos catalog declare CC0; article labels are visual, not per-case lab-confirmed.

## Source quality and case boundaries

Full archive audit: 3,400 images at 800×600. SHA-256 scan found 84 exact-duplicate groups (78 pairs, three triplets, two quadruplets and one quintet), 94 excess copies, 178 file records involved, 24 duplicate groups crossing train/test, and zero cross-class duplicate groups. All duplicate-group members were excluded from the case pool, leaving 3,222 eligible images. The selected 20 images have zero exact duplicates and zero pHash pairs at Hamming distance ≤8.

The sample contains six cases per each of three source classes plus two randomly selected extra class cases. The case unit is one image/leaf; no tree/orchard metadata is available. Scores are agreement with the source visual labels, not confirmed pathogen identification or Syrian/Mediterranean field validation.

## Taxonomy/leaf-surface caveat

The source class “Aculus olearius” is not independently verified for leaf-only images by mite specimen or microscopy. Mature olive leaves naturally have a silvery lower surface due to peltate trichomes, which plausibly confounded some Healthy cases. This does not prove the source labels false; see the post-test review: https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/38-olive-pilot-error-driven-mite-taxonomy-and-leaf-surface-differential-2026-12-11.md

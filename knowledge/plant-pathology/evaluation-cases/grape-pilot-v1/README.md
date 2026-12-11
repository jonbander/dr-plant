# Grapevine pilot blind-case pack v1

**Qualification:** Silver exploratory blind reasoning only. This is not a Gold benchmark, laboratory-confirmed diagnostic series, Syrian/Mediterranean validation, or model test report.

## Contents

- `images/`: 20 anonymized, metadata-stripped individual 1080×1080 JPG cases.
- `sheets/`: four contact sheets, five cases each, with opaque case IDs only.
- `public_manifest.json`: case IDs and non-answer-revealing source-wide context. It does not contain the sealed labels, source row indexes, vineyard IDs, source filenames, image URLs, or precise coordinates.
- `results/answer_key_public.csv`: reference labels, published after the first run was completed. This pack is now unlocked and must not be reused as a new blind test.
- `results/first_semi_blind_run_predictions.csv`: submitted top-1/top-3 guesses and confidence before key opening.
- `results/confusion_matrix.csv` and `results/scorecard.md`: metrics, confusion matrix and limitations.
- `results/scorecard.md`: metrics, confusion matrix and limitations. The original private key has been sanitized for public release; signed URLs and unreliable case-level weather/lighting fields are omitted.

## Blind run instructions

The first semi-blind run has already been completed. Since the key and scorecard are now public, this v1 pack is development/reference material. For a future fair run, create a new case pack and use a fresh conversation with no dataset identity or answer key available.

## Source and attribution

Source images are from **GVLiD: GrapeVine Leaf identification of the Diseases**, Mendeley Data v5, DOI [10.17632/wkymf8bhcg.5](https://doi.org/10.17632/wkymf8bhcg.5), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dataset paper: Gayakwad et al., “A curated dataset of 3,477 high-resolution Grapevine (Vitis vinifera) leaf images for automated detection of Black Rot, Esca, and Leaf Blight diseases,” *Scientific Data* 13, 1203 (2026), [DOI 10.1038/s41597-026-07431-9](https://doi.org/10.1038/s41597-026-07431-9).

Images in this pack are resized/re-encoded only to remove embedded metadata and receive opaque IDs. No diagnosis labels were added to the images. The public source describes expert verification and inter-/intra-rater agreement; per-image laboratory confirmation is not reported. Dataset-wide metadata has known date/class-count discrepancies, documented in dossier 27. The case images may include both vineyard in-situ and neutral-grey ex-situ backgrounds; the exact capture context is not supplied per case.

## Case-unit and interpretation limits

The sample uses one image from each of 20 distinct vineyard identifiers in the public mirror, but leaf/tree IDs are absent. Labels are expert visual categories, not independently laboratory-confirmed pathogens. Scores from this pack should be reported as exploratory visual reasoning against dataset reference labels only.

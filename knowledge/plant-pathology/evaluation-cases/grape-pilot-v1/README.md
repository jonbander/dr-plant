# Grapevine pilot blind-case pack v1

**Qualification:** Silver exploratory blind reasoning only. This is not a Gold benchmark, laboratory-confirmed diagnostic series, Syrian/Mediterranean validation, or model test report.

## Contents

- `images/`: 20 anonymized, metadata-stripped individual 1080×1080 JPG cases.
- `sheets/`: four contact sheets, five cases each, with opaque case IDs only.
- `public_manifest.json`: case IDs and non-answer-revealing source-wide context. It does not contain the sealed labels, source row indexes, vineyard IDs, source filenames, image URLs, or precise coordinates.
- The answer key is deliberately not in this public branch. It is stored separately under the sealed audit workspace on Box until the diagnostic batch is complete.

## Blind run instructions

For a fair run, use a fresh ChatGPT conversation and upload only the four contact sheets (or individual images) plus the prompt in `blind_run_prompt.md`. Do not upload this README, the manifest, the source article, or any answer key. Do not search the web, dataset pages, GitHub, or source folders during the run. Complete all case responses before the key is opened.

## Source and attribution

Source images are from **GVLiD: GrapeVine Leaf identification of the Diseases**, Mendeley Data v5, DOI [10.17632/wkymf8bhcg.5](https://doi.org/10.17632/wkymf8bhcg.5), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Dataset paper: Gayakwad et al., “A curated dataset of 3,477 high-resolution Grapevine (Vitis vinifera) leaf images for automated detection of Black Rot, Esca, and Leaf Blight diseases,” *Scientific Data* 13, 1203 (2026), [DOI 10.1038/s41597-026-07431-9](https://doi.org/10.1038/s41597-026-07431-9).

Images in this pack are resized/re-encoded only to remove embedded metadata and receive opaque IDs. No diagnosis labels were added to the images. The public source describes expert verification and inter-/intra-rater agreement; per-image laboratory confirmation is not reported. Dataset-wide metadata has known date/class-count discrepancies, documented in dossier 27. The case images may include both vineyard in-situ and neutral-grey ex-situ backgrounds; the exact capture context is not supplied per case.

## Case-unit and interpretation limits

The sample uses one image from each of 20 distinct vineyard identifiers in the public mirror, but leaf/tree IDs are absent. Labels are expert visual categories, not independently laboratory-confirmed pathogens. Scores from this pack should be reported as exploratory visual reasoning against dataset reference labels only.

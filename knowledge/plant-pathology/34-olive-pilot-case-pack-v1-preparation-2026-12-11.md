# 34 — Olive pilot case pack v1 preparation (2026-12-11)

## Pack assembled

A 20-case olive-leaf pilot was assembled from the CC0 **Olive Leaf Image Dataset** (Kaggle/Khaos; source paper Alshammari et al. 2022, DOI 10.1155/2022/3998193).

- 20 anonymized 800×600 JPG images.
- Sampling: six images from each of three source classes plus two extra category cases, spread across filename-index ranges.
- The source archive had 84 exact duplicate groups, 94 excess copies, and 24 groups crossing train/test; all duplicate-group members were excluded before sampling.
- Selected pack has zero exact duplicate pairs and zero pHash pairs at Hamming distance ≤8.
- Case IDs are opaque; public manifest omits source class names, source filenames and folder paths.
- Four contact sheets, standardized open differential prompt and attribution were published.

## GitHub case-pack artifact

Branch: https://github.com/jonbander/dr-plant/tree/knowledge/blind-cases-olive-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/olive-pilot-v1

After the prediction batch, the reference key, submitted predictions, confusion matrix and scorecard were published.

## Evaluation boundary

The run was **semi-blind**: source dataset identity and the three source class names were known in-session, while case-to-label mapping was withheld until the 20 responses were submitted. Selected images are detached leaves on a controlled light background; this is not in-situ field-scene testing. Source labels were assigned by an agricultural engineer according to the article, but no case-specific laboratory confirmation or tree/orchard metadata is provided.

The pack is unlocked and is now development/reference material. No model/runtime/code/weights/training or integration changed.

# 31 — Lemon pilot blind-case pack v1 preparation (2026-12-11)

## Pack assembled

A 20-case image-only lemon pilot was assembled from the original (non-augmented) images of the **Comprehensive Lemon Leaf Disease Dataset** (Mendeley Data v1, DOI 10.17632/44nrn4593f.1; dataset record CC BY 4.0).

- 20 original 1000×1000 JPG images.
- Sampling: two images from each of nine dataset source categories, plus two additional cases chosen randomly from source categories. Labels were sealed separately.
- Known exact duplicate groups in the full source archive (one same-class Dry Leaf pair and one cross-class Healthy Leaf/Sooty Mould pair) were excluded from the candidate pool.
- Selected pack: zero exact duplicate pairs and zero pHash pairs at Hamming distance ≤8.
- Case IDs are opaque; public manifest omits source class names, original filenames, folder paths, and per-case tree/orchard identifiers.
- Four contact sheets (five cases per sheet), public manifest and standardized blind-run prompt were prepared.

## GitHub case-pack artifact

Branch: https://github.com/jonbander/dr-plant/tree/knowledge/blind-cases-lemon-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/lemon-pilot-v1

The branch contains anonymized images, contact sheets, attribution, public manifest, blind-run prompt, and—after the batch was completed—sanitized answer key, predictions and scorecard.

## Evaluation boundary

This is a **semi-blind exploratory run**: the mapping of opaque case IDs to labels was withheld until all responses were submitted, but the dataset identity and source class list were known in the earlier conversation. Labels are expert-assisted visual categories; no case-specific laboratory confirmation is stated. The original source is orchard-collected, but case-specific background and tree grouping are unknown.

The pack is unlocked after the first run and is now development/reference material. A future fresh blind test must use new unseen cases, preferably an independent custodian and Gold references. No model/runtime/code/weights/training or integration changed.

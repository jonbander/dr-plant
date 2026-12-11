# 39 — Walnut pilot case pack v1 preparation (2026-12-11)

## Pack assembled

A 20-case walnut image pilot was assembled from **A Labeled Walnut Leaf Disease Original Image Dataset**, Mendeley Data v3, DOI 10.17632/b67kf865yr.3, dataset-record license CC BY 4.0.

- 20 anonymized 512×512 RGB JPG images.
- Sampling: five images from each of four source categories (walnut blister mite, Healthy, Macrophomina-associated charcoal-rot/necrosis category, pear lace bug), spread across filename-index ranges.
- Full file-metadata SHA-256 audit identified 51 exact duplicate groups (50 pairs and one triplet), all cross-class conflicts involving Eriophyes tristriatus, Macrophomina phaseolina and/or Stephanitis pyri. All duplicate-group members were excluded, leaving 3,668 eligible image records.
- The selected 20 cases have zero exact duplicates and zero pHash pairs at Hamming distance ≤8. Selected raw file bytes were fetched via ranged access and SHA-256 matched the Mendeley metadata.
- Opaque case IDs, four contact sheets, standardized prompt, public manifest and attribution were published; the answer key was sealed until the response batch.

## GitHub case-pack artifact

Branch: https://github.com/jonbander/dr-plant/tree/knowledge/blind-cases-walnut-pilot-v1-2026-12-11/knowledge/plant-pathology/evaluation-cases/walnut-pilot-v1

After the run, the public answer key, predictions, confusion matrix and scorecard were published.

## Evaluation boundary

This is a **semi-blind exploratory image-label match**. Dataset identity and four source class names were known in-session; only case-to-label mapping was withheld until predictions were submitted. The Mendeley record reports natural outdoor orchard capture in Hawraman–Halabja, Iraqi Kurdistan, summer 2025, and expert visual inspection with certified agricultural extension specialists. No case-specific laboratory confirmation, cultivar, tree/orchard ID or leaf-surface metadata is stated.

The source set covers four leaf categories only; it does not cover the main walnut pathology differential (notably Xaj bacterial blight and *Ophiognomonia leptostyla* brown spot). The pack is unlocked development/reference material. No model/runtime/code/weights/training or integration changed.

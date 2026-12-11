# Walnut pilot blind-case pack v1

**Qualification:** Silver exploratory image-only reasoning. Source is natural outdoor orchard imagery with expert visual labels; no case-specific laboratory confirmation or public tree/orchard ID is provided. This is not a Gold benchmark and does not cover the full walnut disease differential (notably Xaj bacterial blight and *Ophiognomonia leptostyla* brown spot).

## Contents

- `images/`: 20 anonymized 512×512 RGB JPG images, re-encoded to remove embedded metadata and assigned opaque IDs.
- `sheets/`: four contact sheets, five cases each, with case IDs only.
- `public_manifest.json`: non-answer-revealing host/region/period context; no class labels, source filenames or class directories.
- `blind_run_prompt.md`: standardized open differential prompt.
- The answer key is kept separately until the diagnostic batch is submitted; it is not in this public branch.

## Blind run

Use a fresh ChatGPT conversation and upload only the four contact sheets (or individual images) and the prompt in `blind_run_prompt.md`. Do not provide this README, manifest, source dataset name, source class list, original filenames or answer key. Do not search the web or dataset pages during the batch. Complete all case responses before opening the key.

## Source and attribution

Images are from **A Labeled Walnut Leaf Disease Original Image Dataset**, Mendeley Data v3, DOI [10.17632/b67kf865yr.3](https://doi.org/10.17632/b67kf865yr.3), dataset record license [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The Mendeley description reports 3,771 standardized RGB foliar images captured in natural outdoor orchard environments during summer 2025 across Hawraman–Halabja, Kurdistan Region of Iraq; labels were verified through expert visual inspection with certified agricultural extension specialists.

## Source quality and case boundaries

A full file-level SHA-256 audit via the Mendeley metadata found **51 exact duplicate groups** (50 pairs and one triplet), all cross-class conflicts involving Eriophyes tristriatus, Macrophomina phaseolina and/or Stephanitis pyri; no duplicate group involved Healthy. All duplicate-group members were excluded, leaving 3,668 eligible source images. The selected pack contains five images from each of four source categories, spread across filename-index bins. The selected 20 images have no exact duplicates and no pHash pairs at Hamming distance ≤8.

The source labels are expert visual categories, not pathogen-specific lab confirmations. The `Macrophomina phaseolina` class is treated only as a source visual reference label; its causal status is not assumed. There are no public tree/orchard identifiers, leaf age, cultivar, leaf surface or per-case lab results. The pack is image-level and exploratory; do not interpret its score as regional field validation.

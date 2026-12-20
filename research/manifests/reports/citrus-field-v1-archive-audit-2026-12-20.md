# Citrus Field V1 — archive-level provenance and leakage audit

**Dataset:** *A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves*, Mendeley V1, DOI `10.17632/yc88xf9jg3.1`
**Audit date:** 2026-12-20
**Decision:** **BLOCKED — not eligible for supervised training yet.**
**Scope:** archive integrity, metadata/path reconciliation, class-folder consistency, biological-group leakage, exact and perceptual duplicates, image dimensions, and available EXIF. No model was trained.

## 1. Acquisition and integrity

The public Mendeley record exposed a 467 MB download and states CC BY 4.0. The archive was downloaded to Box quarantine at `/workspace/dataset-cache/citrus-field-v1/`; it was **not** copied into the Git repository. The repository contains only manifests and audit reports, not source images.

| Check | Result |
|---|---:|
| Archive SHA-256 | `2c47885296897ecce6ae482395eb37268ec0962040536a7b3d2d0f04e8b9a292` |
| Archive bytes | 489,812,927 |
| ZIP entries | 611 (610 images + `metadata.csv`) |
| Uncompressed bytes | 495,817,764 |
| ZIP CRC test | Passed (`testzip=None`) |
| Image files / metadata rows | 610 / 610 |
| Unique `Image_ID` values | 610 |
| Unique `(Class, filename)` join keys | 610 |
| Image decode failures | 0 |
| Exact SHA-256 duplicate groups | 0 |
| Formats | 578 JPEG, 32 PNG |

The four class counts match the publisher's totals: Apparently Healthy 161, California Red Scale-like 157, Greasy Spot-like 166, and Greening-like 126. The actual archive folders contain 424 train / 93 val / 93 test images, matching the paper's stated folder counts.

## 2. Metadata and path reconciliation

The `metadata.csv` `Relative_Path` field records split counts of **440 train / 78 val / 92 test**, which do not match the actual archive folders (**424 / 93 / 93**). There are **22 split-path mismatches**: 2 California Red Scale-like, 19 Greasy Spot-like, and 1 Greening-like. The metadata class agrees with the actual class folder for all 610 images when joined uniquely by `(Class, basename)`; no class-folder label mismatch was found.

The source audit manifest preserves both the original metadata path/split and the actual archive path/split. The actual archive folder is used as the observed split for leakage analysis; the source metadata was not edited.

## 3. Biological-group and split leakage

Using actual archive folders and the publisher's raw `Tree_ID` values:

- **6 of 14 Tree_IDs cross train/validation/test:** T02, T04, T06, T07, T08, T10.
- **3 same-class tree leaks:** T02 in California Red Scale-like (train/val); T07 in Greening-like (train/test); T10 in Greasy Spot-like (train/val).
- **0 `(Tree_ID, Leaf_ID)` pairs cross splits** after correcting the 22 path assignments from the actual archive folders. This does not cure the broader tree-level leakage.
- **3 Tree_IDs map to multiple orchard quadrants:** T04 = NE/NW, T07 = SE/SW, T08 = NE/SE.

This confirms that the published category-specific 424/93/93 partition is **not globally tree-disjoint**. The paper's Table 4 quadrant assignments and its per-category split assignments require author clarification before `Tree_ID` can be accepted as a globally reliable physical-tree identifier.

A feasibility check found one **draft-only** global raw-Tree_ID grouping with all four classes represented in each split:

| Split | Tree IDs | Images | Apparently healthy | Red scale-like | Greasy spot-like | Greening-like |
|---|---|---:|---:|---:|---:|---:|
| Train | T01, T02, T03, T07, T08, T09, T11, T13 | 378 | 102 | 112 | 100 | 64 |
| Validation | T04, T06, T12 | 118 | 35 | 21 | 33 | 29 |
| Test | T05, T10, T14 | 114 | 24 | 24 | 33 | 33 |

This is **not an approved split**: it depends on unresolved source `Tree_ID`/quadrant identity, and the test set has only three tree groups. No split manifest was promoted or signed.

## 4. Duplicate audit

The project-standard `drplant-dct-phash-v1` audit was run with ImageMagick 6.9.12-98 Q16, 32×32 grayscale input, 8×8 DCT hash, and Hamming threshold `<=6`.

- 610 images; 609 unique perceptual hashes.
- **5 near-duplicate pairs** remain unresolved (distances 0, 2, 2, 4, 6).
- 0 cross-split pairs; all five pairs are within the train folder.
- 1 cross-label pair (Greening-like vs Apparently Healthy), distance 4; this requires explicit visual label review.
- Exact SHA-256 duplicates: 0.

Pair-level details are in `citrus-field-v1-phash-near-duplicates.csv`; `citrus-field-v1-phash-review.csv` adds the source Image_ID/Tree_ID/Leaf_ID and blank reviewer/decision fields. No pair has been marked reviewed or resolved.

## 5. Image dimensions and EXIF

The paper reports widths 384–4160 px and heights 691–4160 px. ImageMagick inspection found dimensions from **211×304 to 4160×4182**:

- 19 images have width below 384 px.
- 28 images have height below 691 px.
- 1 image has height above 4160 px.
- 30 images are outside at least one reported bound (15 Apparently Healthy and 15 Greening-like; none in the other two classes).

Eighteen Greening-like images expose EXIF `Make=samsung`, `Model=SM-A525M`; all 18 have 2024 EXIF dates. The paper names two devices (Redmi 9C and iPhone 13 mini), so this is an unexplained third-device signal concentrated in one class. Across all images, usable EXIF capture dates occur on 337 images in 2026 and 18 in 2024; 255 images have no usable EXIF date. The paper does not explain the year/device discrepancy. These fields may be incomplete or stale, but they require clarification before use as acquisition provenance or as evidence of one collection season.

## 6. Training implications and blockers

The dataset remains potentially useful for a **four-class visual-category model only**. The publisher explicitly states that labels are expert-assessed visual categories, not laboratory-confirmed causal diagnoses; “Greening-like” is **not confirmed HLB**. The publisher's 94.62% accuracy / 94.24% macro-F1 is not a Dr.Plant result and has not been independently reproduced.

Before a supervised training package can be prepared:

1. Ask the authors to clarify the 22 `Relative_Path` split mismatches and the T04/T07/T08 quadrant conflicts.
2. Confirm whether `Tree_ID` denotes globally unique physical trees across all classes; do not inherit the published category-specific split. If clarified, create a global tree-disjoint split and record the source of group identity.
3. Clarify the 18 Samsung/2024 Greening-like images, the 2024/2026 EXIF date spread, and the 30 image-dimension outliers.
4. Visually review all five pHash pairs, especially the cross-label pair; record pair-level reviewer, decision, and evidence.
5. Cross-source comparison is complete: V1 and V3 share 609/610 exact SHA-256 images, have 299 split differences and 67 Tree_ID/group_id differences, and are not independent. Preserve both source records but treat them as one underlying image corpus; do not use either as an independent holdout for the other.
6. Build per-image evidence references for the expert-assigned visual labels, a signed delivery manifest/profile/split, and owner-controlled trusted Ed25519 verification only after the owner supplies the public trust root.

**Gate state:** `research_training_allowed=false`, `training_authorization=NONE`, `signature_verification_performed=false`. The production model remains disabled. No model training, fine-tuning, label promotion, or group-ID invention occurred.

## 7. Reproducible artifacts

- `research/manifests/staging/citrus-field-v1-source-audit.csv` — 610-row source audit manifest with original and actual paths, raw source Tree_ID/Leaf_ID, SHA-256, dimensions, format, and available EXIF.
- `research/manifests/staging/citrus-field-v1-phash.csv` — same manifest plus project-standard pHash.
- `research/manifests/reports/citrus-field-v1-archive-audit.json` — machine-readable archive audit summary.
- `research/manifests/reports/citrus-field-v1-phash-audit.json` — pHash audit summary.
- `research/manifests/reports/citrus-field-v1-phash-near-duplicates.csv` — five unresolved pair records.
- `research/manifests/reports/citrus-field-v1-phash-review.csv` — pair review worksheet with source Tree_ID/Leaf_ID and blank reviewer/decision fields.
- `research/manifests/reports/citrus-field-v1-v3-overlap-2026-12-20.md` — cross-version SHA/pHash overlap findings and training implications.
- `research/manifests/reports/citrus-field-v1-v3-overlap.json` — machine-readable cross-version overlap summary.
- `research/manifests/reports/citrus-field-v1-v3-exact-overlap.csv` — 609 exact image matches with split/group crosswalk.
- `research/manifests/reports/citrus-field-v1-v3-phash-crossmatches.csv` — ten directional rows for five additional non-exact pHash pair groups.

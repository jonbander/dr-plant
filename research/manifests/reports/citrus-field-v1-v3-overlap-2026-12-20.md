# Citrus Field V1 ↔ V3 cross-source overlap audit

**Decision:** the two Mendeley records are **not independent datasets**. Treat them as two releases/repackagings of essentially the same image corpus.

## Records compared

- V1: `10.17632/yc88xf9jg3.1`, *A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves*.
- V3: `10.17632/szsms728jf.3`, *Field-Based Citrus Leaf Disease Image Dataset*.
- Compared the 610-row SHA-256/pHash manifest for V1 against the existing 610-row SHA-256/pHash manifest for V3. No source images were copied into the repository for this comparison.

## Results

| Comparison | Result |
|---|---:|
| V1 images / V3 images | 610 / 610 |
| Exact SHA-256 matches | **609** (99.84% of each release) |
| V1-only / V3-only images | 1 / 1 |
| Class-label mismatches among 609 exact matches | **0** |
| Split assignments differ among exact matches | **299 / 609** |
| V1 `Tree_ID` differs from V3 `group_id` among exact matches | **67 / 609** |
| Additional cross-version pHash matches at Hamming distance ≤6, excluding exact SHA matches | 10 directional rows representing 5 underlying near-duplicate pair groups |

The V1-only image is `test/Greening-like_Symptoms/img_053.jpg` (`IMG_0405`, Tree T07, Leaf L_199). The V3-only image is `California red scale (Aonidiella aurantii)/T01/img_001.jpg`. Their nearest cross-version pHash distances are 16 and 20 respectively, so neither is a near-duplicate of the other release's remaining images at the audit threshold.

All 609 exact-byte matches retain the same class label after normalizing the class names. The class-count difference between releases is explained by the one V1-only Greening-like image and one V3-only Red Scale-like image; this is not a relabeling of the 609 shared images.

## Split and group reconciliation

The releases assign different train/validation/test splits to **299** of the 609 identical images. Their group identifiers also differ for **67** identical images. The V1 source `Tree_ID` to V3 `group_id` crosswalk is:

| V1 Tree_ID | V3 group_id mapping for exact matches |
|---|---|
| T01 | T01: 47 |
| T02 | T02: 46 |
| T03 | T03: 55 |
| T04 | T04: 61 |
| T05 | T05: 48 |
| T06 | T06: 41 |
| T07 | T07: 53 |
| T08 | T08: 73; T010: 10 |
| T09 | T09: 54 |
| T10 | T10: 9; T010: 33 |
| T11 | T11: 19 |
| T12 | T12: 16 |
| T13 | T13: 20 |
| T14 | T01: 13; T02: 11 |

The old V3 `group_id` values must not be assumed equivalent to the V1 source `Tree_ID`. In particular, V3 uses `T010`, while V1 separates those records across T08 and T10; V1 T14 records map to V3 T01/T02. These differences require provenance clarification. The V1 `Tree_ID`/quadrant conflicts and global tree leakage documented in the archive audit still apply.

## Cross-version perceptual matches

After excluding the 609 exact SHA matches, the pHash comparison found five underlying near-duplicate pair groups at Hamming distances 0, 2, 2, 4, and 6 (the CSV stores ten directional V1-to-V3 rows). Three groups cross the two releases' split assignments, and one group is cross-label. The distance-0 pair has different SHA-256 values and swapped-looking filenames (`img_095`/`img_108`) within the Greening-like/T07 subset. These pairs remain for visual review; no pair has been adjudicated.

## Training implications

1. Do not count V1 and V3 as two independent datasets, and do not use one as an external holdout for the other.
2. Do not combine their manifests or concatenate their image folders; 609 images would be duplicated byte-for-byte.
3. Use V1 only as a candidate metadata revision for the shared corpus, while preserving the old V3 record and all original paths/hashes.
4. Resolve the 67 group-ID discrepancies and 299 split discrepancies. Then resolve V1's Tree_ID/quadrant conflicts, same-class tree leakage, 22 metadata split-path mismatches, and five pHash pair groups.
5. A separate orchard/site dataset is still required for independent external validation.

**Status:** overlap confirmed; V1/V3 are one underlying image corpus for Dr.Plant evaluation purposes. This audit does not authorize training and does not change any label, group ID, split, or production model state.

## Reproducible artifacts

- `citrus-field-v1-v3-exact-overlap.csv` — 609 exact SHA-256 matches with both paths, labels, splits, and group IDs.
- `citrus-field-v1-v3-phash-crossmatches.csv` — ten directional non-exact SHA pHash matches.
- `citrus-field-v1-v3-overlap.json` — machine-readable summary and unmatched-file details.

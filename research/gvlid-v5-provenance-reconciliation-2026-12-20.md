# GVLiD V5 — source provenance reconciliation audit

**Audit date:** 2026-12-20

**Dataset:** GVLiD: Grapevine Leaf Disease Dataset, version 5

**Source DOI:** `10.17632/wkymf8bhcg.5`

**Verdict:** **BLOCKED — not eligible for supervised training yet.**

This audit uses only the public source records and existing Dr Plant repository records listed below. **Scope of this new audit only:** it did not download or re-extract the 860 MB archive; the earlier repository audit had already downloaded and audited the archive (see §2.5). This audit did not inspect image pixels, train or evaluate a model, or change any image manifest, label, split, model, or training script. No group ID is created and no evidence status is promoted.

## 1. Source and citation details

| Record | Identifier / location | Use in this audit |
|---|---|---|
| Mendeley Data V5 landing page | <https://data.mendeley.com/datasets/wkymf8bhcg/5>; DOI `10.17632/wkymf8bhcg.5` | Publisher description, stated image count, classes, image size, collection context, and license. |
| Scientific Data descriptor | <https://doi.org/10.1038/s41597-026-07431-9>; published 2026-06-03 | Peer-reviewed claims about collection site/season, devices, annotation review, metadata, validation scripts, and kappa. |
| Public author repository | <https://github.com/MilindGayakwad/DNN> | Repository context only. |
| Public metadata file | [METADATA/metadata.json](https://github.com/MilindGayakwad/DNN/blob/main/METADATA/metadata.json); blob SHA `8c3a2dfc8e744ba83245d973e2593a8a191318bf` | Pinned public metadata. |
| Public annotation subset | [metadata.csv](https://github.com/MilindGayakwad/DNN/blob/main/metadata.csv) | 200-row annotation subset. |
| Public validation script | [gvlid_validation.py](https://github.com/MilindGayakwad/DNN/blob/main/gvlid_validation.py) | Validation-script scope. |
| Dr Plant training queue | `research/2026-11/DATASETS_TRAINING_QUEUE.md` | Existing blocked status and prior archive findings. |
| Dr Plant GVLiD audit record | `research/2026-11/gvlid-v5/audit-report.json`, `folder-metadata-conflicts.csv`, `source-metadata.json` | Prior archive audit; quoted here, not re-run. |
| Dr Plant gate rules | `research/split-protocol.md`, `docs/TRAINING_PIPELINE.md` | No invented group IDs; no training without per-image evidence and biological grouping. |

**Dataset citation as recorded by the source:** Gayakwad et al., *GVLiD: Grapevine Leaf Disease Dataset*, version 5, Mendeley Data, DOI `10.17632/wkymf8bhcg.5`. The landing page states CC BY 4.0.

**Paper citation:** Scientific Data descriptor for GVLiD, published 2026-06-03, DOI `10.1038/s41597-026-07431-9`. The title and full author list should be taken from the DOI record rather than reconstructed here.

**Code/metadata citation:** `MilindGayakwad/DNN`: [METADATA/metadata.json](https://github.com/MilindGayakwad/DNN/blob/main/METADATA/metadata.json), blob SHA `8c3a2dfc8e744ba83245d973e2593a8a191318bf`; [metadata.csv](https://github.com/MilindGayakwad/DNN/blob/main/metadata.csv); [gvlid_validation.py](https://github.com/MilindGayakwad/DNN/blob/main/gvlid_validation.py). No commit SHA or retrieval date beyond the supplied blob pin is asserted.

## 2. Evidence ledger

### 2.1 Verified facts about the pinned public metadata

The pinned [METADATA/metadata.json](https://github.com/MilindGayakwad/DNN/blob/main/METADATA/metadata.json) blob contains:

- 3,477 records.
- 3,477 unique `Image_ID` values and 3,477 unique filenames.
- 28 `Vineyard` IDs and 28 GPS points.
- 3,477 timestamps, all on 2023-06-15.
- The device `Redmi Note 10 5G` and one sensor string on all rows.

These are facts about the public metadata file. They do not by themselves prove that the metadata is temporally correct, that every image has a valid GPS coordinate, or that the vineyard IDs are biologically verified.

Raw `Disease_Type` counts in the metadata:

| `Disease_Type` | Rows |
|---|---:|
| Black Rot | 809 |
| Esca | 888 |
| Healthy | 1,109 |
| Leaf Blight | 671 |
| **Total** | **3,477** |

### 2.2 Computed checks from the public metadata files

- **Filename prefix versus metadata label:** the prefix-vs-`Disease_Type` comparison gives **1,344 mismatches**. This is a separate computed check from the independently recorded **1,344 folder/metadata conflicts** in §2.5; the equal totals do not make them the same check or establish which label is correct, and filename prefixes are not treated as authoritative.
- **Annotation subset:** the public [metadata.csv](https://github.com/MilindGayakwad/DNN/blob/main/metadata.csv) has 200 annotation-subset rows. Recomputed from that file, there were **7 initial Expert_A vs Expert_B disagreements** and **2 still disagree after Round 2**. The other 198 rows agree after Round 2.

| `Sr_No` | Remaining disagreement after Round 2 | Metadata `Disease_Type` | Status |
|---:|---|---|---|
| 52 | Black Rot vs Esca | Black Rot | Unresolved |
| 388 | Leaf Blight vs Black Rot | Black Rot | Unresolved |

Even taking the paper's claimed aggregate kappa of 0.86–0.92 as given, it does not resolve these two row-level unresolved cases.

### 2.3 Inspected public validation-script scope

The public [gvlid_validation.py](https://github.com/MilindGayakwad/DNN/blob/main/gvlid_validation.py) computes SHA-256 checksums, image-quality metrics, non-null metadata completeness, and optional kappa from an annotation subset. It does **not** verify those SHA-256 hashes against a trusted manifest, and it does **not** cross-check path/folder labels, metadata labels, filename labels, date/device/location consistency, or unresolved annotation rows.

### 2.4 Publisher and author claims not independently verified here

The following are recorded as claims, not as archive-verified facts:

- The Mendeley V5 page says the dataset contains 3,477 high-resolution grape leaf images in four classes, at 1080×1080, from field visits and different angles, under CC BY 4.0.
- The Scientific Data paper claims vineyard in-situ images, expert-verified annotations, metadata, and kappa 0.86–0.92.
- The paper states collection from Tasgaon, Sangli district, over one growing season from July to November 2023, using two smartphone camera sensors.
- The paper reports validation scripts and a 200-image annotation subset.

These claims are not independently verified in this new audit because this audit did not download or re-inspect the archive. The earlier repository audit had already downloaded and audited it (§2.5).

### 2.5 Existing repository records (quoted, not re-run)

- The training queue currently records GVLiD V5 as **downloaded**, with **1,344 folder/metadata label conflicts** and **extensive exact duplicate groups**, and **blocked pending author clarification**.
- `research/2026-11/gvlid-v5/audit-report.json` records the archive SHA-256 as `7a83cd28a8342683e8715d9295edbd5eaca46939cbb65eae4ce02d87c548e16b`. The earlier audit had already downloaded and audited the archive; this new audit did not re-download or re-hash it.
- The same audit record reports folder-side class counts of Black Rot 808, Esca 888, Healthy 1,109, and Leaf Blight 672. Those differ from the metadata-side counts for Black Rot and Leaf Blight.
- The same audit record reports **1,963 unique SHA-256 images**, **446 exact duplicate groups** covering **1,514 files**, **3 cross-label exact duplicate groups**, and **2 near-duplicate pairs** among the SHA-256-unique images at the recorded Hamming threshold of 5. These figures are quoted from the existing record, not recomputed in this audit.
- A prior curated two-class Esca/Healthy subset of **1,323 images** was retained and its pHash review passed. That curated subset is not evidence that the full four-class archive is label-consistent or duplicate-free.
- The split protocol and training pipeline require verified per-image provenance, expert label review, near-duplicate review, and real group IDs. They explicitly prohibit inventing group IDs where metadata is absent and prohibit deriving group IDs from filenames.

## 3. What reconciles and what does not

| Area | What agrees | What does not reconcile | Consequence |
|---|---|---|---|
| Image count | Metadata has 3,477 records and 3,477 unique IDs/filenames; the source claims 3,477 images; the existing audit records 3,477 source images and metadata rows. | No archive path-level join was performed in this new audit; the 860 MB archive was not re-opened here. The earlier repository audit had already downloaded and audited the archive (§2.5). | A matching total does not prove that each archive file maps to the correct metadata row or label. |
| Labels | Metadata has four classes with counts summing to 3,477; the existing audit records the same four class names. | Two separate checks: 1,344 folder/metadata conflicts (existing repository audit record) and 1,344 prefix-vs-metadata mismatches (computed here); equal totals do not make them the same check. Folder-side and metadata-side counts also differ for Black Rot and Leaf Blight. | No authoritative per-image label source is established. Folder names, metadata labels, and filename prefixes cannot be used interchangeably; filename prefixes are not authoritative. |
| Annotation review | 198 of 200 annotation-subset rows agree after Round 2. | Rows `Sr_No` 52 and 388 remain unresolved; the paper reports only an aggregate kappa. | The annotation evidence is not fully resolved at row level. |
| Capture time | Metadata contains a timestamp on every row. | All 3,477 timestamps are on 2023-06-15, while the paper describes collection from July to November 2023. | Time provenance is inconsistent until the metadata field is explained or corrected. |
| Device/sensor | Metadata names a device and sensor on every row. | All rows say Redmi Note 10 5G and one sensor string, while the paper describes two smartphone camera sensors. | Device provenance is inconsistent until the field is explained or corrected. |
| Location/grouping | Metadata has 28 Vineyard IDs and 28 GPS points. | Per-image GPS completeness and accuracy are not established; exact GPS values are blank in the repository's curated manifest; the metadata anomalies weaken confidence in the grouping fields. | Vineyard/site-independent splitting cannot be claimed yet. |
| Duplicates | The prior 1,323-image two-class subset passed pHash review. | The existing full-archive audit reports 446 exact duplicate groups, 1,514 files in those groups, 3 cross-label groups, and 2 near-duplicate pairs among unique hashes. | The raw four-class archive is not yet deduplicated and label-reconciled for supervised training. |
| Validation | The public script computes SHA-256 checksums, image-quality metrics, non-null metadata completeness, and optional kappa from an annotation subset. | It does not verify hashes against a trusted manifest or reconcile path/folder labels, metadata labels, filename labels, date, device, location, or unresolved annotation rows. | Passing that script cannot satisfy the Dr Plant per-image evidence gate. |

This audit does not establish which side of each conflict is correct, and it does not allege misconduct. It establishes that the public records available here do not yet provide an authoritative, per-image label and provenance mapping.

## 4. Exact blockers

**B1. No authoritative per-image label mapping.**

Two separate checks produce the same total: the existing repository audit records **1,344 folder/metadata conflicts**, and the filename-prefix-vs-`Disease_Type` comparison computed here gives **1,344 mismatches**. They are not the same check, and the matching totals do not establish which label is correct or make filename prefixes authoritative. The folder-side and metadata-side class counts also differ for Black Rot and Leaf Blight in the existing audit record. Choosing the folder, the metadata field, or the filename prefix as ground truth would be an unsupported assumption. Every image needs an explicit archive-path-to-metadata join before any label is admitted.

**B2. Capture time and device provenance are inconsistent with the paper.**

All metadata timestamps are on 2023-06-15, while the paper describes July–November 2023. All rows name one device and one sensor string, while the paper describes two smartphone sensors. These may be templating or export artifacts, but that is not established. Until explained or corrected, the metadata cannot support a claim of verified capture-session or device provenance.

**B3. Two annotation-subset rows remain unresolved.**

`Sr_No` 52 remains Black Rot vs Esca, and `Sr_No` 388 remains Leaf Blight vs Black Rot; metadata says Black Rot for both. The paper's aggregate kappa does not adjudicate either row. The metadata value is not an automatic tie-breaker. These rows need qualified expert/author review or quarantine.

**B4. The public validation script does not cover the required reconciliation.**

[gvlid_validation.py](https://github.com/MilindGayakwad/DNN/blob/main/gvlid_validation.py) computes SHA-256 checksums, image-quality metrics, non-null metadata completeness, and optional kappa from an annotation subset. It does not verify those hashes against a trusted manifest and does not cross-check path/folder labels, metadata labels, filename labels, date/device/location consistency, or unresolved annotation rows. It therefore cannot serve as a label or provenance gate for training.

**B5. Duplicate and cross-label copies are unresolved for the full archive.**

The existing audit record reports 446 exact duplicate groups covering 1,514 files, including 3 cross-label groups, plus 2 near-duplicate pairs among SHA-256-unique images. The prior 1,323-image two-class subset's clean pHash result does not clear the raw four-class archive.

**B6. No verified biological grouping or leakage-safe split.**

Twenty-eight Vineyard IDs and 28 GPS points exist, but the metadata time/device anomalies and the absence of a per-image provenance check mean they cannot yet be treated as verified biological groups. The repository's split protocol forbids inventing group IDs and forbids filename-derived groups. No vineyard-disjoint or site-independent split can be declared from the current evidence.

**B7. This new audit did not perform archive path-level reconciliation.**

In this new audit, the 860 MB archive was not downloaded or re-opened, so no new path-level join was made. The earlier repository audit had already downloaded and audited the archive (§2.5) and recorded folder/metadata conflicts and duplicate hashes; this new audit quotes those records without re-running them. Resolving the remaining conflicts and reconciling every archive member to its metadata row still requires an authorized archive-level reconciliation.

## 5. Safe next actions

1. **Request author clarification.** Ask the authors to identify the authoritative label source; explain the 1,344 folder/metadata conflicts and the separate 1,344 prefix-vs-metadata mismatches (equal totals, not the same check); explain why all timestamps are on 2023-06-15 while the paper reports July–November 2023; explain the single device/sensor string versus the paper's two sensors; provide a corrected per-image mapping if one exists; and adjudicate `Sr_No` 52 and 388. Ask for the exact license/attribution terms for the image files, not only the landing page.
2. **Recover the original archive under a separate, authorized audit step.** Do not train. Verify the archive checksum, extract to a quarantined location, and build a row-level reconciliation table joining archive relative path, folder label, `Image_ID`, `image_filename`, `Disease_Type`, Vineyard, GPS, timestamp, device, SHA-256, duplicate group, and review status. Do not use filename prefixes as definitive labels.
3. **Resolve the two annotation rows.** Have a qualified plant-health reviewer examine the original images for `Sr_No` 52 and 388, record reviewer role, review date, and method, and either adjudicate or quarantine them. Do not copy the metadata label into the annotation record without review.
4. **Audit GPS, time, and device provenance.** Determine whether the fields are templated, exported incorrectly, or genuine. Cross-check against available EXIF where possible. If per-image vineyard/site identity cannot be established, do not claim vineyard-disjoint evaluation.
5. **Deduplicate and quarantine.** Reconcile exact SHA-256 duplicates, perceptual near-duplicates, and cross-label duplicate groups. Preserve every original path and provenance record. Do not place copies of the same image or near-duplicate group across train, validation, and test.
6. **Only then run the training gate.** Build the per-image audit manifest, populate provenance and label-review fields only from documented evidence, assign group IDs only from verified vineyard/site/session provenance, and run the split checks. Until that passes, keep the dataset out of supervised training.

## 6. Verdict and unblocking checklist

**Verdict: BLOCKED — not eligible for supervised training yet.**

The source is a promising public grape dataset with a peer-reviewed descriptor and unusually rich metadata. The current public evidence, however, does not provide an authoritative per-image label and provenance mapping, and it leaves 1,344 folder/metadata label conflicts, a separate computed total of 1,344 filename-prefix mismatches, and two unresolved annotation rows. Training on either folder labels or metadata labels would encode an unverified assumption.

The dataset may remain a **reference-only** source record for provenance study. The prior two-class Esca/Healthy research artifact remains a separate, source-specific model; it is not evidence that the full four-class V5 archive is ready.

Unblocking checklist:

- [ ] Author-confirmed or archive-proven authoritative label mapping for all 3,477 images.
- [ ] All 1,344 folder/metadata conflicts individually resolved or quarantined with evidence.
- [ ] `Sr_No` 52 and 388 adjudicated by a qualified reviewer or quarantined.
- [ ] Capture-time, device, sensor, and GPS anomalies explained or corrected.
- [ ] Exact, near-duplicate, and cross-label duplicate groups reconciled with provenance preserved.
- [ ] Verified biological group IDs for splitting; no filename-derived or invented group IDs.
- [ ] Split validation passes with no group leakage.
- [ ] License and attribution confirmed for the actual image files.
- [ ] No training or model promotion until every item above is complete.

## 7. Audit record

- New report: `research/gvlid-v5-provenance-reconciliation-2026-12-20.md`.
- Queue pointer added in `research/2026-11/DATASETS_TRAINING_QUEUE.md`; its blocked status is unchanged.
- No code, tests, image manifest, label file, split file, model, or training script was changed.
- This new audit downloaded no archive (the earlier repository audit had already downloaded and audited the 860 MB archive); no model was trained; no group ID was created; no evidence status was promoted.

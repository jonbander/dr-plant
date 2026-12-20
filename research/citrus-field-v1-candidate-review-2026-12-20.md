# Citrus Field V1 (Mendeley `yc88xf9jg3.1`) — candidate evidence review

**Review date:** 2026-12-20

**Dataset:** A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves, version 1

**Source DOI:** `10.17632/yc88xf9jg3.1`

**Decision:** **PROMISING CANDIDATE — NOT YET TRAINING-READY**

This review uses only the public source records and existing Dr Plant repository records listed below. It did **not** download images or archives, inspect image pixels, compute hashes, train or evaluate a model, or change any code, model file, label, manifest, split, or signed gate. **No group IDs were created and no evidence status was promoted.**

This is a different Mendeley record from the existing Citrus Field V3 dataset (`10.17632/szsms728jf.3`, 611 images). The two DOIs must not be treated as identical, nor as independent sources, until image hashes and metadata are compared.

## 1. Exact citations

| Record | Identifier / location | Use in this review |
|---|---|---|
| Mendeley Data V1 landing page | <https://data.mendeley.com/datasets/yc88xf9jg3/1>; DOI `10.17632/yc88xf9jg3.1`; published 2026-11-23, version 1; contributor Wafae Hamdaoui | Publisher description, stated 610 images, four visual classes, Fès-Meknès collection context, visual-category scope, provided 424/93/93 folder organization, and CC BY 4.0 licence. |
| Data Descriptor paper | Hamdaoui, W.; Elmouhtadi, M.; Workneh, A.D.; Segura-Garcia, J.; Baiz, Z.; Torres-Sospedra, J.; El Hilali Alaoui, A. *A Field Image Dataset of Expert-Annotated Citrus Leaf Health Conditions from a Moroccan Orchard*. **Data** 2026, 11(12), 345. <https://www.mdpi.com/2306-5729/11/12/345>; DOI `10.3390/data11120345`; published 2026-12-15 | Peer-reviewed claims about collection protocol, tree count, metadata columns, recommended tree-group partition, expert-review scope, limitations, and preliminary ResNet18 metrics. |
| Dr Plant training queue | `research/2026-11/DATASETS_TRAINING_QUEUE.md` | Existing queue status and prior completed citrus result. |
| Dr Plant coverage snapshot | `docs/TRAINING_COVERAGE-2026-11-25.md` | Prior Citrus Field V3 record and audit findings. |
| Dr Plant V3 pHash audit | `research/manifests/reports/citrus-field-v3-phash-audit.json` | Prior V3 near-duplicate audit result. |
| Dr Plant split protocol | `research/split-protocol.md` | Tree/orchard-disjoint citrus splitting rule; no filename-derived or invented group IDs. |
| Dr Plant training gate | `research/training-gates/README.md` | Required per-image evidence, licence, biological grouping, and trusted Ed25519 public key. |

**Dataset citation as recorded by the source:** Hamdaoui, W. *A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves*, version 1, Mendeley Data, 2026, DOI `10.17632/yc88xf9jg3.1`. The landing page states CC BY 4.0.

## 2. Evidence ledger: facts, paper claims, and project prior results

### 2.1 Verified facts about the public records

- The Mendeley V1 page (published 2026-11-23) states **610 images** in **four visual classes**: Apparently Healthy **161**, Greasy spot-like symptoms **166**, California red scale-like signs **157**, and Greening-like symptoms **126** (total 610).
- It states collection in a citrus orchard in **Fes, Morocco** (Fès-Meknès region), annotation assisted by domain expert **Dr. Zakariae Baiz**, and a **CC BY 4.0** licence.
- It describes the annotations as **visual categories observed in the images**, not causal or laboratory diagnosis.
- The Mendeley description states the download is organized into **training 424 / validation 93 / test 93** class folders.
- These are facts about the public landing page; the actual archive contents, per-image metadata, and licence terms on the image files have not been independently inspected.

### 2.2 Paper claims (publisher-reported, not independently verified here)

- Published **2026-12-15** in *Data* 11(12), 345, DOI `10.3390/data11120345`.
- Collected in the Fès-Meknès region of Morocco (Fès; study farm La Ferme De Aziza, latitude 33.945298, longitude −5.042272) between **July and September**, using two smartphones (Android Redmi 9C and iPhone 13 mini), in JPG and PNG formats.
- Sampling covered **4 orchard quadrants (NE, NW, SE, SW)** and **14 physical trees** (T01–T14).
- Following screening from 1,281 initial images (85 excluded, 215 duplicates removed, 371 excluded after expert review), the final dataset has **610 images** in the same four visual categories (161/166/157/126).
- Per-image metadata provides **`Image_ID`, `Tree_ID`, and `Leaf_ID`**, plus acquisition information and relative path.
- Recommended **tree-group-level partition**: **424 train / 93 validation / 93 test**, with all four categories represented in each subset. The paper names validation/test trees **per category**: healthy validation Tree 06 and test Tree 12; California red scale-like validation Tree 14 and test Tree 04; greasy spot-like validation Tree 10 and test Tree 06; greening-like validation Tree 04 and test Tree 08.
- **Tree-leakage ambiguity in the published split:** the category-specific assignments reuse the same `Tree_ID` in different splits across categories: **T06** is validation for apparently healthy but test for greasy spot-like, and **T04** is validation for greening-like but test for California red scale-like. Separately, the paper's Table 4 lists **T04, T07, and T08 under two orchard quadrants each**, despite describing **14 physical trees**. This means the published 424/93/93 split is **not demonstrably globally tree-disjoint across classes** unless the authors clarify whether these IDs identify physical trees or category-scoped composite groups. This review has not downloaded the metadata to check it.
- Labels were reviewed by a **plant pathology expert based only on visual examination**, with **no laboratory confirmation** of causal agents. The paper explicitly says **Greening-like must not be interpreted as confirmed huanglongbing (HLB)** or presence of its associated bacteria, and that "Apparently Healthy" means absence of visible symptoms/signs in the image.
- The paper reports a preliminary ResNet18 (ImageNet-pretrained) experiment: **test accuracy 94.62%**, balanced accuracy 94.75%, macro-precision 93.92%, macro-recall 94.75%, **macro-F1 94.24%**, trained on the training subset and selected/monitored on validation.
- The paper lists limitations: one orchard/region and limited July–September period; four visual categories only; possible multiple photographs of the same leaf/tree and acquisition-condition correlations; and no laboratory confirmation.

### 2.3 Dr Plant prior results for the **different** Citrus Field V3 record

These are prior project records for DOI `10.17632/szsms728jf.3` ("Field-Based Citrus Leaf Disease Image Dataset V3", **611 images**), not for this new DOI:

- `docs/TRAINING_COVERAGE-2026-11-25.md` records that the old research run retained **610 images** after quarantining one metadata/path conflict, with a historical tree-held-out benchmark of **test accuracy 86.57%**, **macro-F1 85.76%**, and a tree-disjoint split of 332/144/134 (14 trees).
- The same document records that a later **pHash audit found 5 near-duplicate pairs** (1 cross-split and 1 cross-label) and an alternate partition audit found **13 group-leakage conflicts**. Split integrity is therefore **FAIL**, and a rerun is required before acceptance.
- `research/manifests/reports/citrus-field-v3-phash-audit.json` records `status: FAIL`, `rows: 610`, `unique_phashes: 609`, `near_duplicate_pairs: 5`, `cross_split_pairs: 1`, `cross_label_pairs: 1`, at Hamming threshold 6 (32×32 DCT pHash, 8×8 hash).

**Warning on metrics:** The paper's **94.62% accuracy / 94.24% macro-F1 is a publisher-reported result, not a Dr Plant result, and it has not been independently reproduced.** It is **not comparable** to the prior V3 run (86.57% / 85.76%): the datasets are different Mendeley records, the splits and preprocessing have not been verified as equivalent, the V3 result is itself under a failed split-integrity audit, and neither result establishes field diagnosis. Do not present them as a head-to-head benchmark.

## 3. Candidate suitability

**Task fit — visual-category classification only.** The dataset is a plausible candidate for a **four-class citrus leaf visual-category classification task** (apparently healthy / greasy spot-like / California red scale-like / greening-like) because it is field-acquired, has stated per-image tree and leaf identifiers, an explicit tree-group partition proposal, and CC BY 4.0 licensing. Its explicit visual-category framing and documented lack of laboratory confirmation make it suitable only for that limited task, **not** for confirmed pathogen diagnosis, disease diagnosis, or pesticide decisions.

**Why the metadata could matter.** `Tree_ID` and `Leaf_ID` are exactly the kind of biological grouping provenance that the Dr Plant split protocol requires for citrus (tree-disjoint, preferably orchard/site-disjoint for external testing). If the downloaded metadata is complete and consistent, it could later support a documented tree-disjoint split without inventing group IDs. That remains conditional on download-time audit; the public description alone is not sufficient.

**Blocker — published split is not demonstrably globally tree-disjoint.** Do not accept the paper's 424/93/93 partition as a globally tree-disjoint split. The paper's Section 4.5 assigns validation/test trees per visual category and reuses the same IDs across categories in different splits: **T06** is validation for apparently healthy but test for greasy spot-like; **T04** is validation for greening-like but test for California red scale-like. Table 4 also lists **T04, T07, and T08 in two orchard quadrants each**, despite describing **14 physical trees**. Unless the authors clarify whether `Tree_ID` values are physical-tree identifiers or category-scoped composite groups, the published split cannot be shown to keep each physical tree in one split globally. After download, reconcile `Tree_ID` across all classes and quadrants and construct a global tree-disjoint split; if physical-tree identity cannot be resolved, mark the dataset unsuitable for a claimed tree-disjoint evaluation rather than inheriting the published split.

**Limitations to carry into any use:**
- **One orchard, one region** (Fès, Morocco), one collection season (July–September); no multi-site or multi-season generalization.
- Only **14 physical trees**, 4 orchard quadrants; some trees are named as validation/test for specific categories, so category coverage and group sizes are narrow.
- **No laboratory confirmation**; labels are expert-assigned visual categories only. "Greening-like" is not confirmed HLB, "Greasy spot-like" and "California red scale-like" are visual likenesses, and "Apparently Healthy" only means no visible symptoms.
- **Four categories only**; mixed stress, other diseases/disorders, and classes outside these four are not covered.
- Multiple photographs of the same leaf/tree (different angles/times) and device/condition correlations may exist, requiring duplicate/near-duplicate and group review.
- Small sample size (610 images, 126 in the smallest class) and a single reported split; reported metrics may reflect tree/site-specific cues.

## 4. Cross-source overlap risk with Citrus Field V3

The new record (`10.17632/yc88xf9jg3.1`, 610 images) and existing V3 (`10.17632/szsms728jf.3`, 611 source images) are **different Mendeley records** and must be tracked separately. However, both are field-based citrus leaf image datasets with a Morocco-linked collection context and similar class themes, and the new paper's own provenance (Fès orchard, July–September) could overlap in source imagery, leaves, trees, or re-encoded copies with V3. They must **not** be treated as identical or independent until compared by content:

- exact **SHA-256** comparison of all files, and
- **perceptual hash (pHash)** near-duplicate comparison across the two sources (and within the new source), including cross-label and cross-split review.

If any overlap is found, both sources must quarantine duplicates and avoid claiming independent external evaluation across them. Combining them for training/evaluation before this comparison is not allowed.

## 5. Exact checks required

### 5.1 Pre-download checks (before any image/archive download)

1. Confirm the Mendeley record version and DOI (`yc88xf9jg3.1`), publication date, contributor, and that the landing-page licence is still **CC BY 4.0**. Verify the licence/attribution terms for the actual downloadable image files, not only the landing page.
2. Record the record's file list, sizes, archive format, and if available API/file checksums without downloading bulk content.
3. Confirm no prior download of this DOI exists in the repository and that it is distinct from V3 (`szsms728jf.3`).
4. Confirm the download/storage destination is approved and quarantined, and that any donation of images preserves all original filenames/paths and source metadata.
5. Confirm that the trusted Ed25519 public key `config/training-gate/trusted-ed25519-public.pem` is **still absent**; no training profile or split can be signed yet. Do not bypass the gate.
6. Confirm the intended task scope is **visual-category classification only** and obtain an explicit research-use decision; no diagnosis claim or clinical/pesticide use.

### 5.2 Post-download checks (after authorized download, before any gate/profile/training)

1. **Delivery integrity:** archive and per-file SHA-256 manifest; record bytes, file count, and formats; verify no hidden/extra files and exact match to the publisher listing.
2. **Count and label reconciliation:** confirm 610 images and class counts 161 apparently healthy / 166 greasy spot-like / 157 California red scale-like / 126 greening-like; compare folder names, metadata class/label fields if any, and filenames; quarantine any conflict.
3. **Metadata join:** verify every image maps to exactly one row with `Image_ID`, `Tree_ID`, `Leaf_ID`, relative path, and acquisition fields; check uniqueness of `Image_ID` and path; check null/missing values; reconcile tree/quadrant assignments (including the apparent T04/T07/T08 quadrant duplication in the paper's Table 4) and determine whether `Tree_ID` is a physical-tree ID or a category-scoped composite group.
4. **Biological grouping and global tree-disjoint split:** treat `Tree_ID` (and `Leaf_ID` for same-leaf views) as grouping candidates only after metadata consistency review; document evidence source and hash per the training gate. Do not invent group IDs or derive them from filenames. **Do not inherit the published 424/93/93 split** because T04 and T06 are placed in different splits across categories. Reconcile tree identity globally across all classes and quadrants, then verify/construct a global tree-disjoint split (every physical tree in exactly one split) that covers all four classes; if physical-tree identity cannot be resolved, mark the dataset unsuitable for a claimed tree-disjoint evaluation. Keep every leaf (including multi-angle views) within one split.
5. **Duplicate audits:** exact SHA-256 duplicate check; pHash near-duplicate audit with documented algorithm/version/threshold and pair-level review; specifically review all cross-split and cross-label pairs; quarantine unresolved cases. Review same-leaf multi-angle images for leakage across splits.
6. **Cross-source overlap audit against V3:** compare all new image SHA-256 hashes and pHashes against the V3 manifest/archive (including temporally or spatially plausible overlaps), plus metadata provenance. Record any matches and quarantine/reconcile before using either source for independent evaluation.
7. **Label evidence and review scope:** inspect whether any per-image label-review records exist beyond the paper's aggregate statement; if not, record labels as expert-assigned visual categories requiring signed per-image evidence before training. Do not promote to causal diagnosis; keep "Greening-like" explicitly non-confirmed HLB.
8. **Training gate:** after all above, build the signed delivery manifest, dataset profile, split manifest, near-duplicate report and resolution if any, taxonomy map, and per-image evidence records; run the structural readiness tool, then the full signed gate with the owner-supplied trusted public key. Until every requirement passes, keep status **NO-GO**.

## 6. Decision and unblocking checklist

**Decision: PROMISING CANDIDATE — NOT YET TRAINING-READY.**

The source is a relevant, properly licensed, field-acquired citrus dataset with useful tree/leaf metadata and an explicit limitation that labels are visual categories, not confirmed diagnoses. It is suitable for consideration for a **visual-category classification** research task. It is not yet training-ready because the archive has not been downloaded or audited in Dr Plant, per-image metadata and labels are unverified, the published split is not demonstrably globally tree-disjoint (category-specific tree reuse and quadrant inconsistencies must be resolved), cross-source overlap with V3 is unknown, no trusted Ed25519 public key exists, and no signed profile/split/evidence package exists.

- [ ] Pre-download licence and file-list verification completed.
- [ ] Authorized archive downloaded to quarantine with integrity manifest.
- [ ] 610 count, class counts, and paths reconciled; conflicts quarantined.
- [ ] `Image_ID`/`Tree_ID`/`Leaf_ID` join and quadrant/tree consistency verified; whether `Tree_ID` is a physical tree or category-scoped composite group clarified/reconciled.
- [ ] Exact and pHash duplicate audit completed; cross-split/cross-label pairs resolved.
- [ ] Cross-source overlap with V3 (`szsms728jf.3`) audited and documented.
- [ ] Published 424/93/93 split not accepted as globally tree-disjoint; a global tree-disjoint (and site-independent where possible) split validated, or dataset marked unsuitable if physical-tree identity cannot be resolved; no invented group IDs.
- [ ] Signed delivery manifest, profile, split, near-duplicate report, taxonomy map, and per-image evidence prepared.
- [ ] Trusted Ed25519 public key added by owner via reviewed change; signed training gate passes its declared task scope.
- [ ] No confirmed-diagnosis, production, or pesticide-recommendation claim.

## 7. Audit record

- New report: `research/citrus-field-v1-candidate-review-2026-12-20.md`.
- Queue update: separate row for `10.17632/yc88xf9jg3.1` in `research/2026-11/DATASETS_TRAINING_QUEUE.md`; old Citrus Field V3 record left separate and unchanged. Queue row notes the category-specific published split/global tree-leakage audit requirement.
- No code, model file, image label, image manifest, split manifest, or signed gate was modified; no images downloaded; no training performed; no group ID created; no evidence status promoted.

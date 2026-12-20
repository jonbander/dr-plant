# Citrus Field V1 (Mendeley `yc88xf9jg3.1`) — candidate evidence review

**Review date:** 2026-12-20

**Dataset:** A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves, version 1

**Source DOI:** `10.17632/yc88xf9jg3.1`

**Decision:** **PROMISING CANDIDATE — NOT YET TRAINING-READY**

This review began with the public source records and existing Dr Plant repository records. On 2026-12-20, the 467 MB V1 archive was subsequently downloaded to Box quarantine at `/workspace/dataset-cache/citrus-field-v1/` and audited at archive level. The archive remains outside the Git repository; only audit manifests/reports are stored here. No model was trained or evaluated, no source label was changed, no group ID was invented, and no evidence status was promoted.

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
- The archive was downloaded and inspected on 2026-12-20; computed results are recorded in section 2.3 and `research/manifests/reports/citrus-field-v1-archive-audit-2026-12-20.md`.

### 2.2 Paper claims (publisher-reported, not independently verified here)

- Published **2026-12-15** in *Data* 11(12), 345, DOI `10.3390/data11120345`.
- Collected in the Fès-Meknès region of Morocco (Fès; study farm La Ferme De Aziza, latitude 33.945298, longitude −5.042272) between **July and September**, using two smartphones (Android Redmi 9C and iPhone 13 mini), in JPG and PNG formats.
- Sampling covered **4 orchard quadrants (NE, NW, SE, SW)** and **14 physical trees** (T01–T14).
- Following screening from 1,281 initial images (85 excluded, 215 duplicates removed, 371 excluded after expert review), the final dataset has **610 images** in the same four visual categories (161/166/157/126).
- Per-image metadata provides **`Image_ID`, `Tree_ID`, and `Leaf_ID`**, plus acquisition information and relative path.
- Recommended **tree-group-level partition**: **424 train / 93 validation / 93 test**, with all four categories represented in each subset. The paper names validation/test trees **per category**: healthy validation Tree 06 and test Tree 12; California red scale-like validation Tree 14 and test Tree 04; greasy spot-like validation Tree 10 and test Tree 06; greening-like validation Tree 04 and test Tree 08.
- **Tree-leakage ambiguity in the published split:** the category-specific assignments reuse the same `Tree_ID` in different splits across categories: **T06** is validation for apparently healthy but test for greasy spot-like, and **T04** is validation for greening-like but test for California red scale-like. Separately, the paper's Table 4 lists **T04, T07, and T08 under two orchard quadrants each**, despite describing **14 physical trees**. This means the published 424/93/93 split is **not demonstrably globally tree-disjoint across classes** unless the authors clarify whether these IDs identify physical trees or category-scoped composite groups. The archive-level metadata audit confirms that T04, T07, and T08 each map to two quadrant values; see section 2.3.
- Labels were reviewed by a **plant pathology expert based only on visual examination**, with **no laboratory confirmation** of causal agents. The paper explicitly says **Greening-like must not be interpreted as confirmed huanglongbing (HLB)** or presence of its associated bacteria, and that "Apparently Healthy" means absence of visible symptoms/signs in the image.
- The paper reports a preliminary ResNet18 (ImageNet-pretrained) experiment: **test accuracy 94.62%**, balanced accuracy 94.75%, macro-precision 93.92%, macro-recall 94.75%, **macro-F1 94.24%**, trained on the training subset and selected/monitored on validation.
- The paper lists limitations: one orchard/region and limited July–September period; four visual categories only; possible multiple photographs of the same leaf/tree and acquisition-condition correlations; and no laboratory confirmation.


### 2.3 Archive-level computed results (2026-12-20)

The public 467 MB archive was downloaded to Box quarantine and checked. It contains 611 ZIP entries (610 images plus `metadata.csv`); the ZIP CRC test passed. Archive SHA-256: `2c47885296897ecce6ae482395eb37268ec0962040536a7b3d2d0f04e8b9a292`. All 610 images decoded; there are 610 unique `Image_ID` values and unique `(Class, filename)` join keys. Actual class folders match metadata class for all 610 rows.

- **Split-path mismatch:** the archive folders contain 424/93/93, but `metadata.csv` `Relative_Path` values imply 440/78/92. **22 rows** have a metadata split that disagrees with the actual folder (2 Red Scale-like, 19 Greasy Spot-like, 1 Greening-like). The source manifest preserves both paths/splits; source metadata was not edited.
- **Tree leakage:** six raw `Tree_ID` values cross archive splits (T02, T04, T06, T07, T08, T10); three also cross splits within the same class. No `(Tree_ID, Leaf_ID)` pair crosses splits when the actual archive folders are used. T04, T07, and T08 each map to two quadrant values.
- **Duplicates:** zero exact SHA-256 duplicate groups. The project-standard `drplant-dct-phash-v1` audit found five unresolved near-duplicate pairs at Hamming distance `<=6`, all within train; zero cross-split and one cross-label pair.
- **Image integrity/dimensions:** zero decode failures; 578 JPEG and 32 PNG. Thirty images fall outside the paper-reported bounds (19 below minimum width, 28 below minimum height, one above maximum height); outliers are split between Apparently Healthy (15) and Greening-like (15).
- **EXIF:** 18 Greening-like images expose `Make=samsung`, `Model=SM-A525M`, all with 2024 dates, despite the paper listing Redmi 9C and iPhone 13 mini. Across all images, usable EXIF dates occur on 337 images in 2026 and 18 in 2024; 255 have no usable date.

A draft raw-`Tree_ID` global grouping can place all four classes in every split (train 378 / validation 118 / test 114), but it is **not approved**: the tree/quadrant identity conflicts need author clarification, and the test partition contains only three tree groups. Detailed counts, paths, hashes, and pair references are in the archive audit report and 610-row source manifest.

### 2.4 Dr Plant prior results for the **different** Citrus Field V3 record

These are prior project records for DOI `10.17632/szsms728jf.3` ("Field-Based Citrus Leaf Disease Image Dataset V3", **611 images**), not for this new DOI:

- `docs/TRAINING_COVERAGE-2026-11-25.md` records that the old research run retained **610 images** after quarantining one metadata/path conflict, with a historical tree-held-out benchmark of **test accuracy 86.57%**, **macro-F1 85.76%**, and a tree-disjoint split of 332/144/134 (14 trees).
- The same document records that a later **pHash audit found 5 near-duplicate pairs** (1 cross-split and 1 cross-label) and an alternate partition audit found **13 group-leakage conflicts**. Split integrity is therefore **FAIL**, and a rerun is required before acceptance.
- `research/manifests/reports/citrus-field-v3-phash-audit.json` records `status: FAIL`, `rows: 610`, `unique_phashes: 609`, `near_duplicate_pairs: 5`, `cross_split_pairs: 1`, `cross_label_pairs: 1`, at Hamming threshold 6 (32×32 DCT pHash, 8×8 hash).

**Warning on metrics:** The paper's **94.62% accuracy / 94.24% macro-F1 is a publisher-reported result, not a Dr Plant result, and it has not been independently reproduced.** It is **not comparable** to the prior V3 run (86.57% / 85.76%): the datasets are different Mendeley records, the splits and preprocessing have not been verified as equivalent, the V3 result is itself under a failed split-integrity audit, and neither result establishes field diagnosis. Do not present them as a head-to-head benchmark.

## 3. Candidate suitability

**Task fit — visual-category classification only.** The dataset is a plausible candidate for a **four-class citrus leaf visual-category classification task** (apparently healthy / greasy spot-like / California red scale-like / greening-like) because it is field-acquired, has stated per-image tree and leaf identifiers, an explicit tree-group partition proposal, and CC BY 4.0 licensing. Its explicit visual-category framing and documented lack of laboratory confirmation make it suitable only for that limited task, **not** for confirmed pathogen diagnosis, disease diagnosis, or pesticide decisions.

**What the downloaded metadata provides—and does not prove.** The archive contains 610 metadata rows with unique `Image_ID` values and source `Tree_ID`/`Leaf_ID` fields. Every image joins uniquely by `(Class, filename)`, and metadata class agrees with the actual class folder for all 610 images. However, 22 metadata `Relative_Path` split assignments disagree with the actual archive folders, six `Tree_ID` values cross actual splits, and three `Tree_ID` values map to multiple quadrants. The raw IDs are useful grouping evidence, but they are not yet reliable enough to approve a global physical-tree split.

**Blocker — published split is not globally tree-disjoint.** Do not accept the paper's 424/93/93 partition as a globally tree-disjoint split. In the actual archive folders, **six** raw `Tree_ID` values cross splits (T02, T04, T06, T07, T08, T10), including **three same-class leaks** (T02 California Red Scale-like, T07 Greening-like, T10 Greasy Spot-like). The metadata also maps T04 to NE/NW, T07 to SE/SW, and T08 to NE/SE. A draft raw-Tree_ID grouping can cover all four classes in all splits (378/118/114), but it is not approved until the authors clarify physical-tree identity and quadrant assignments.

**Limitations to carry into any use:**
- **One orchard, one region** (Fès, Morocco). The paper reports July–September collection, but archive EXIF dates span 2024 and 2026; the actual collection years/season count need author clarification. No multi-site generalization is possible from this source alone.
- The paper claims **14 physical trees** across 4 orchard quadrants; three raw Tree_ID values map to two quadrants each, and six Tree_ID values cross published splits, so physical-tree identity and group independence are unresolved.
- **No laboratory confirmation**; labels are expert-assigned visual categories only. "Greening-like" is not confirmed HLB, "Greasy spot-like" and "California red scale-like" are visual likenesses, and "Apparently Healthy" only means no visible symptoms.
- **Four categories only**; mixed stress, other diseases/disorders, and classes outside these four are not covered.
- Multiple photographs of the same leaf/tree (different angles/times) and device/condition correlations may exist, requiring duplicate/near-duplicate and group review.
- Small sample size (610 images, 126 in the smallest class) and a single reported split; reported metrics may reflect tree/site-specific cues.

## 4. Cross-source overlap with Citrus Field V3 (confirmed)

The new record (`10.17632/yc88xf9jg3.1`, 610 images) and existing V3 (`10.17632/szsms728jf.3`, 610 audited images) are **different Mendeley records but nearly the same image corpus**. The cross-source comparison is complete:

- **609/610 images match exactly by SHA-256** (99.84% overlap); each release has one unmatched image.
- The 609 exact matches have **zero class-label mismatches**, but **299 split assignments differ** and **67 V1 `Tree_ID` values differ from V3 `group_id`**.
- There are five additional cross-version pHash near-duplicate pair groups at Hamming distances 0, 2, 2, 4, and 6; three cross the two versions' split assignments and one is cross-label.

Therefore, treat V1 and V3 as **two releases of one underlying image corpus**, not as independent datasets or independent validation sources. Preserve the records separately for provenance, do not concatenate their images, and do not use one as an external holdout for the other. The detailed 609-row crosswalk is in `research/manifests/reports/citrus-field-v1-v3-exact-overlap.csv`; the pair audit is in `citrus-field-v1-v3-phash-crossmatches.csv` and the summary in `citrus-field-v1-v3-overlap.json`.

## 5. Exact checks required

### 5.1 Pre-download checks (completed)

1. Verified Mendeley V1, DOI, publication date, contributor, CC BY 4.0 landing-page licence, and the 467 MB Download All link.
2. Recorded the archive size, ZIP entry count, SHA-256, metadata SHA-256, and ZIP CRC result.
3. Confirmed this DOI is a distinct Mendeley record from V3 (`szsms728jf.3`); subsequent SHA/pHash comparison shows 609/610 exact image overlap, so the records are not independent.
4. Downloaded to Box quarantine outside the Git repository; no source images were committed.
5. Confirmed the trusted Ed25519 public key `config/training-gate/trusted-ed25519-public.pem` remains absent; no profile/split was signed.
6. Kept intended task scope to **visual-category classification only**, not confirmed disease diagnosis or pesticide use.

### 5.2 Post-download checks (completed; unresolved findings remain)

1. **Delivery integrity:** passed ZIP CRC; recorded archive SHA-256, metadata SHA-256, 611 entries, and 610 images.
2. **Count and label reconciliation:** 610 images and four class counts match; class folder and metadata class agree for all 610 rows.
3. **Path reconciliation:** 22 metadata `Relative_Path` split assignments disagree with actual archive folders; both values are preserved in the source audit manifest and must be resolved/author-confirmed before final packaging.
4. **Biological grouping:** six Tree_ID values cross actual splits; three cross within the same class; T04/T07/T08 have conflicting quadrant assignments. No group IDs were invented.
5. **Duplicates:** zero exact SHA duplicates; five pHash pairs remain unresolved (one cross-label); no cross-split pHash pair.
6. **Image integrity:** all 610 images decode; 30 are outside the paper-reported dimension bounds; 18 Greening-like images have Samsung/2024 EXIF not explained by the paper.
7. **Cross-source overlap against V3:** still pending; compare SHA-256 and pHash against the old V3 archive/manifest before combining or claiming independent evaluation.
8. **Label evidence and gate:** labels remain expert-assigned visual categories, not causal diagnoses. No signed profile, split, evidence package, or trusted public key exists; the full gate remains **NO-GO**.

## 6. Decision and unblocking checklist

**Decision: PROMISING CANDIDATE — NOT YET TRAINING-READY.**

The source is a relevant, CC BY 4.0 field-acquired citrus dataset suitable for consideration for a **visual-category classification** research task only. The archive-level audit confirms 610 images and class-folder agreement, but also found 22 metadata split-path mismatches, six global tree-split leaks (three within the same class), three tree/quadrant conflicts, five unresolved pHash pairs (one cross-label), 30 images outside the paper-reported dimension range, and 18 Greening-like images with Samsung SM-A525M/2024 EXIF despite the paper listing Redmi 9C and iPhone 13 mini. Cross-source overlap is confirmed: V1 and V3 share 609/610 exact SHA-256 images, with 299 split and 67 group-ID differences; they are not independent. The owner trust key and signed package are absent. The dataset is therefore **not training-ready**.

- [x] Mendeley V1 record, DOI, CC BY 4.0 landing-page licence, and 467 MB archive listing verified.
- [x] Archive downloaded to Box quarantine; SHA-256 and ZIP CRC recorded.
- [x] 610 image count, four class counts, and actual archive split counts verified; 22 metadata split-path mismatches recorded but not silently corrected in the source.
- [x] `Image_ID`/`Tree_ID`/`Leaf_ID` metadata join audited; 22 path mismatches and three tree/quadrant conflicts remain unresolved.
- [x] Exact SHA-256 and pHash audits completed: zero exact duplicate groups; five near-duplicate pairs remain unresolved, including one cross-label pair.
- [x] Cross-source overlap with V3 audited: 609/610 exact SHA-256 matches, zero label mismatches among exact matches, 299 split differences, 67 group-ID differences; five additional pHash pair groups reviewed as unresolved.
- [ ] Author clarifies T04/T07/T08 quadrant assignments and whether `Tree_ID` is globally unique; a global tree-disjoint split is independently reviewed and approved.
- [ ] EXIF device/date anomalies and 30 image-dimension outliers are reconciled or individually reviewed.
- [ ] Signed delivery manifest, profile, split, near-duplicate report, taxonomy map, and per-image evidence prepared.
- [ ] Trusted Ed25519 public key added by owner via reviewed change; signed training gate passes its declared task scope.
- [ ] No confirmed-diagnosis, production, or pesticide-recommendation claim.

## 7. Audit record

- Candidate review: `research/citrus-field-v1-candidate-review-2026-12-20.md`.
- Archive audit: `research/manifests/reports/citrus-field-v1-archive-audit-2026-12-20.md` and machine-readable JSON.
- Source audit manifest: `research/manifests/staging/citrus-field-v1-source-audit.csv`; pHash manifest and pair report are in the same staging/reports directories.
- Cross-source overlap report: `research/manifests/reports/citrus-field-v1-v3-overlap-2026-12-20.md`, JSON summary, 609-row exact overlap crosswalk, and pHash crossmatch file.
- Queue update: V1 remains a separate provenance record, but V1/V3 are treated as the same underlying image corpus, not independent datasets.
- Source images remain in Box quarantine and were not committed to Git. No code, model weights, image labels, production manifest, or signed gate was changed; no training was performed; no group ID was invented; no evidence status was promoted.

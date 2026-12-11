# 30 — Citrus/lemon dataset intake and qualification audit (2026-12-11)

**Scope:** evaluate candidate sources for blind image-only citrus case testing, with field context, expert label evidence, licensing and direct archive quality. No model/runtime/code/weights/training or integration changed.

## Directly audited datasets

> **Correction note (2026-12-11):** The first draft of this dossier contained a misparsed class-count summary. This revision uses the exact archive folder counts and matches the source paper's Table 2. The selected 20-case key and pilot metrics were based on the actual source folder labels and are unchanged.

### A. Citrus Fruits and Leaves dataset — Rauf et al. / Mendeley Data v2
- Dataset DOI: 10.17632/3f83gxmv57.2; record license **CC BY 4.0**.
- Direct archive inspection: 759 image files, 609 leaves and 150 fruits. Leaf class counts: Black spot 171, Canker 163, Greening 204, Melanose 13, Healthy 58. Fruit class counts are separate and are not used in the leaf pilot.
- Exact SHA-256 duplicate groups: **0** across the 759 images. Most images are 256×256 (729 files); the remaining 30 have varying dimensions.
- Dataset record says images were collected in Sargodha under the Citrus Research Center and manually annotated by a domain expert. A secondary dataset survey reports uniform gray laboratory backgrounds; the original paper does not fully specify the per-image capture context. No orchard/tree case IDs or case-specific lab confirmation are documented.
- **Decision: Silver controlled-background image classification/reference set, not a natural field Gold set.** Useful for morphology only. The 13-image Melanose class is too small for a stable class-specific claim.

Archive digests:
- Mendeley wrapper ZIP SHA-256: `03c3c018094b85dfb08ae6a6ac95b4111554a16ed94ec5f55342c77dbeaf2f67`
- Dataset inner ZIP SHA-256 (matches Mendeley API file hash): `9786d349b136a6e45359e64ababc857496d5909b313811707e0cb28a951977c7`

### B. Comprehensive Lemon Leaf Disease Dataset — Mendeley Data v1 original images
- Dataset DOI: 10.17632/44nrn4593f.1; data record license **CC BY 4.0**. Dataset article: Siam et al., *Data in Brief* 58 (2024), 111244, DOI 10.1016/j.dib.2024.111244.
- Original archive direct audit: 1,354 JPG images, all 1000×1000. Correct source class counts (direct directory count, matching the data paper's Table 2): Anthracnose 100, Bacterial Blight 105, Citrus Canker 178, Curl Virus 115, Deficiency Leaf 193, Dry Leaf 186, Healthy Leaf 210, Sooty Mould 153, Spider Mites 114.
- Data description reports orchard collection in Charpolisha, Jamalpur, Bangladesh, July–September 2024, under agricultural expert guidance. Case-specific background, leaf/tree ID and lab confirmation are not specified. The augmented 9,000-image package was excluded from all evaluation use.
- Full original archive exact SHA-256: `d6774d1588a2a0fe6c6c7b65cb93e581dc1b262260f9eaa945727873a237f8fa` (matches Mendeley API).
- Exact duplicate audit: **2 groups, 2 excess files**. One duplicate group is within Dry Leaf; the other is an exact cross-class conflict between Healthy Leaf and Sooty Mould. All members of both groups were excluded from the pilot sample.
- **Decision: Silver exploratory field/orchard-source image set, not Gold.** Expert-assisted visual labels, no per-case lab confirmation or orchard/tree independence. The original image capture background is not documented per case.

### C. CitrusUAT — qPCR-confirmed HLB source lead
- Zenodo record 8294078, DOI 10.5281/zenodo.8294078; record license **CC BY 4.0**; 953 images across 12 categories; 1.89 GB ZIP.
- Source paper describes leaf samples from orange groves in Tamaulipas and San Luis Potosí, Mexico, photographed in a portable studio under controlled lighting and homogeneous background. **HLB is qPCR-confirmed** (43 HLB samples reported); other class labels are primarily expert visual categories and should not be promoted to lab-confirmed.
- Zenodo direct file endpoints returned HTTP 403 from the cloud-box download path during this pass; archive and case-level labels were not inspected. No images were ingested into a test pack.
- **Decision: promising Gold-reference candidate for the HLB subset only, conditional on obtaining the raw data and matching each image to qPCR evidence.** Controlled-background image setting means it is not an in-situ field-scene benchmark.

### D. Multi-format sweet orange leaf dataset — Mendeley Data v2
- DOI 10.17632/f7cr74mwpj.2; record license **CC BY 4.0**. Dataset description reports 5,813 original leaf images and 11 classes, with plant-pathologist expert labeling and field collection context. Version 2 also includes a 272 MB cGAN augmented archive; augmented images must be excluded from blind testing.
- The original `Sweetorange.zip` is 5.03 GB. The Mendeley outer archive can be range-inspected, but its nested file is deflate-compressed and the direct file endpoint returned 403; no full image archive was downloaded or case-level audit performed. No accessible mirror was found in this pass.
- Published exact coordinates conflict with the stated Bangladesh collection location; exact coordinates are treated as unreliable and are not used as case metadata.
- **Decision: strong Silver field-source lead, not admitted to a sealed set until original images, class labels, duplicates and grouping metadata are directly qualified.**

## Other candidate boundaries

- **Morocco field-based citrus dataset, Mendeley v4** (dossier 27): 610 unique image hashes but CSV path/split inconsistencies; Tree_ID and Leaf_ID groups cross the supplied splits. Exploratory Silver only, not tree-independent Gold.
- **Bangladesh large-scale lemon dataset, Mendeley v3** (DOI 10.17632/8d9fv6kpt3.3): 17,586 image-level categories and expert review claimed, but individual leaves are photographed against a plain white background; no tree grouping verified. Reference-only for in-situ field scenes, Silver for controlled visual symptom recognition.
- **Qiu et al. citrus complex-background dataset** (PMC10711083): article describes an image/text dataset and expert-corrected diagnostic descriptions, but a direct full image archive was not located. The supplementary file endpoint did not yield an accessible raw image dataset in this pass. Reference-only pending data access.
- **Citrus UAT and sweet-orange dataset** remain candidate sources, not approved Gold test sets, until file-level access and per-case evidence are verified.

## Citrus pilot status

The lemon pilot pack was assembled from the 1,354 original (non-augmented) dataset images:
- 20 cases across nine source categories; two cases/category plus two randomly selected extra category cases.
- One image per case; opaque case IDs; metadata stripped; no source labels or folder paths in public case sheets.
- Duplicate screening removed the known duplicate/conflicting-label groups from the candidate pool; selected pack has zero exact duplicate pairs and zero pHash pairs at distance ≤8.
- The key was withheld until the prediction batch; the pack is now unlocked after a semi-blind run. Results are in dossier 32. This is an image-level exploratory match to expert-assisted dataset labels, not a causal or regional field validation.

## Source links
- Rauf et al. Citrus Fruits and Leaves dataset, Mendeley v2: https://data.mendeley.com/datasets/3f83gxmv57/2
- Original dataset article: https://pmc.ncbi.nlm.nih.gov/articles/PMC6731382/
- Comprehensive Lemon Leaf Disease Dataset, Mendeley v1: https://data.mendeley.com/datasets/44nrn4593f/1
- Dataset article: https://pmc.ncbi.nlm.nih.gov/articles/PMC11732584/
- CitrusUAT Zenodo: https://zenodo.org/records/8294078
- CitrusUAT NIAID record: https://data.niaid.nih.gov/resources?id=zenodo_8294077
- Sweet orange Mendeley v2: https://data.mendeley.com/datasets/f7cr74mwpj/2
- Sweet orange dataset paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC11295629/
- Qiu citrus complex-background dataset paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC10711083/
- Morocco citrus Mendeley v4: https://data.mendeley.com/datasets/szsms728jf/4
- Bangladesh lemon v3: https://data.mendeley.com/datasets/8d9fv6kpt3/3

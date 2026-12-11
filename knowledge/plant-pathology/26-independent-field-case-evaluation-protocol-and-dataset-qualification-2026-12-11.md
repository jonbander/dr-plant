# 26 — Independent field-case evaluation protocol and dataset qualification (2026-12-11)

**Purpose:** prepare a fair, genuinely unseen, independent diagnostic-reasoning evaluation for grapevine, citrus/lemon, walnut and olive after the four-crop literature phase. This is a knowledge/evaluation-protocol artifact only. No model, code, runtime, labels, weights or training changed.

## 1. Decision and scope

The four-crop literature phase is considered sufficiently consolidated to start qualifying external field cases. It is **not** sufficient to claim L4 case-tested or L5 field-validated mastery.

The evaluation should test reasoning from evidence, not image memorization or merely selecting a familiar disease name. Cases must preserve host/context, symptom morphology, competing causes, evidence strength and diagnostic uncertainty. No new crop is added.

## 2. Case record schema

Every candidate case must have a stable opaque case ID and the following record. Sensitive farm/person identifiers stay out of the public knowledge branch; use an anonymized orchard/tree code.

### A. Provenance and sampling
- crop/host species and cultivar/rootstock if known;
- region/country, climate/production setting (anonymized enough to protect grower);
- collection date/season, phenological stage, leaf flush/age;
- orchard/block/tree identifier; plant and leaf sampling unit;
- image author/source, dataset/version, image capture date, original source URL/DOI;
- image reuse/license and attribution conditions; permission status;
- field acquisition vs lab/studio/detached-leaf setting, camera distance, lighting, background;
- original image hash and perceptual duplicate-group ID (hash is internal, not necessarily public).

### B. Clinical/plant-pathology context
- affected organ(s): leaf, shoot, trunk/wood, fruit, husk, root; never transfer causal evidence between tissues without direct evidence;
- leaf surface (adaxial/abaxial), age, canopy position, symptom distribution (single leaf/tree/block/orchard);
- detailed visible symptom descriptors: shape, margin, color pattern, texture, progression, lesions/halos, mines/blisters, distortion, defoliation;
- visible signs vs symptoms clearly separated; microscopy/signs described only if actually observed;
- recent weather: rainfall, leaf wetness, temperature, humidity, drought/heat/frost, wind; note missing values;
- irrigation, nutrition, pesticide/herbicide, pruning, soil/root, orchard history when available;
- observed co-occurrence and plausible abiotic/biotic alternatives.

### C. Reference diagnosis and evidence
- expert label(s), ranked if mixed/uncertain;
- expert credentials/domain, date and method of review (anonymized);
- evidence class per dossier 25: detected / isolated / associated / pathogenic in test / reproduced-and-reisolated / field-confirmed;
- laboratory method, target, controls, sample tissue, result and lab report reference where applicable;
- diagnosis confidence and explicit limitations;
- adjudication outcome if two reviewers disagree;
- case usability decision: gold, silver, reference-only, or reject.

### D. Evaluation safeguards
- split/group identity by orchard/block/tree and source publication/dataset; all images of same tree, same sequence, same original case or near-duplicates remain in one split;
- whether the candidate source or case appeared in the knowledge base, model training, previous prompts, or prior testing;
- blind status and disclosure policy;
- inclusion/exclusion reason and evaluator access log.

## 3. Dataset qualification grades

| Grade | Qualification | Use |
|---|---|---|
| Gold | Natural field case; provenance and license verified; label adjudicated by qualified crop/pathology expert; appropriate lab/microscopy evidence for pathogen-specific or regulated claims when feasible; sufficient context; duplicates/leakage controlled | Sealed blind test and headline metrics |
| Silver | Field image and expert/domain label documented, but causal lab confirmation, metadata or adjudication is incomplete | Secondary analysis, sensitivity checks; not pooled as Gold |
| Reference-only | Label is symptom-only, source-reported, synthetic, studio/lab, weakly documented, or not independently adjudicated | Learning/reference or exploratory comparison; never headline blind score |
| Reject | License unclear/restrictive for intended use, label unsupported or contradictory, tissue/host mismatch, irrecoverable duplicate/leakage, image unusable, or provenance absent | Exclude; log reason |

Expert label does not automatically equal causal confirmation. Labels should be precise to the level the evidence supports: syndrome, suspected disease, organism-associated, or laboratory-confirmed.

## 4. Blind testing protocol

1. **Freeze the knowledge snapshot:** record commit SHA, dossier versions and date before cases are opened.
2. **Case custodian seals answer keys:** custodian should not be the assistant producing diagnoses; case labels and lab reports are withheld from the diagnostic prompt.
3. **Case sampling:** stratify across four crops, common differential groups, leaf age/phenology, geography, cultivar where possible, and field acquisition variability. Include difficult look-alikes and abiotic cases; do not select only textbook-clean examples.
4. **No case leakage:** group split by orchard/block/tree/source/publication and deduplicate exact/perceptual images. A different crop from same image source may still share leakage; document source-level grouping.
5. **Standardized prompt:** provide the same case image(s) and fixed context fields to each attempt. Do not provide answer-revealing file names, dataset class directory names, captions or EXIF metadata.
6. **Independent response:** require a ranked differential (top 3), evidence for/against each, key missing observation/test, confidence (calibrated ordinal or numeric), and explicit abstention/urgent laboratory referral when indicated.
7. **No answer feedback during the sealed run:** do not tune wording, retrieve case labels or update knowledge after each answer. Run the batch first.
8. **Adjudicate after completion:** custodian compares predictions with gold reference and records discrepancies, including label ambiguity and evaluator mistakes.
9. **Report all results:** publish counts by grade/crop/class, exclusions, top-1/top-3, macro-F1 only when labels/classes and case independence support it, calibration, abstention coverage, false confident calls, and confusion patterns. Do not report a single inflated accuracy without denominator and grade.
10. **Error analysis before any next phase:** revise knowledge only after test set is unlocked and error causes are documented. A revised knowledge snapshot needs a new unseen test set; the old sealed set becomes development data.

## 5. Pilot size and interpretation

- First pilot target: **at least 20 independent cases per crop** (80 total) to check protocol usability, label quality and failure modes—not to claim high statistical confidence or field mastery.
- For headline evaluation, target **50+ Gold cases per crop** where feasible, with multiple differential categories and meaningful independent orchard/tree/source groups. If this target cannot be reached, report the actual small sample and wide uncertainty; do not pretend balance.
- A category with fewer than 10 Gold cases is exploratory; do not publish a stable class-specific performance claim.
- Report confidence intervals and case clustering; image count is not the same as independent case count.
- A pass threshold must be pre-registered before opening answers. This dossier does not declare a pass threshold yet.

## 6. Candidate dataset triage from sources read

### Grapevine — expertized FD/confounding dataset (Mendeley Data, DOI 10.17632/3dr9r3w3jn.1)
URL: https://data.mendeley.com/datasets/3dr9r3w3jn/1
- 1,483 RGB vine images; field proximal sensing over 2020–2021; five French varieties.
- Expert scouting annotations at vine/image scale; 744 images symptom boxes, 128 masks.
- CC BY 4.0 declared.
- Strong candidate for **silver-to-gold qualification** for FD/ESCA/confounder cases, after inspecting label methods and group structure. Image-level diagnosis from experts in field is useful, but lab confirmation for every case is not asserted. Scope is narrow; not a general grape disease test set.

### Citrus/lemon — Bangladesh large-scale lemon dataset (Mendeley Data, DOI 10.17632/8d9fv6kpt3.1)
URL: https://data.mendeley.com/datasets/8d9fv6kpt3/1
- 17,609 images from four named Bangladesh farm locations; smartphone photos under real farm conditions; 18 labels including canker, scab, leaf miner, mites, nutrient-like categories.
- Dataset record describes agricultural expert validation and CC BY 4.0.
- Candidate for **silver qualification** pending examination of actual case-level metadata, adjudication details, duplicate/near-duplicate groups, per-class evidence and exact label semantics. Country/cultivar/context transfer to Mediterranean/Syria is not assumed. Some category names (e.g. “deficiency”, “curl leaf”, “yellow spot”) need strict semantic verification.

### Citrus — Morocco field-based dataset (Mendeley record mirrored by Lanfrica)
URL: https://lanfrica.com/en/record/field-based-citrus-leaf-disease-image-dataset
Underlying dataset: https://data.mendeley.com/datasets/szsms728jf
- 611 images reportedly collected in Fes-Meknes, Morocco; greasy spot, greening, California red scale, healthy; domain expert manually annotated; CC BY 4.0 stated by the catalog record.
- Promising regional field reference; currently **silver/reference-only pending direct Mendeley metadata, file contents, label protocol and independent confirmation**. Greasy-spot label must not be assumed equivalent to Mediterranean greasy-spot-like syndrome from dossier 21.

### Olive — 3,400-image study dataset (Alshammari et al., 2022)
URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC9357740/
- Healthy, Aculus olearius and peacock spot; labels reportedly assisted by an agricultural engineer.
- Publication is CC BY, but image dataset redistribution/reuse conditions and field acquisition/independent case structure need checking in source/supplement.
- **Reference-only candidate at present**; not Gold. Dataset labels do not establish lab-confirmed cause or orchard-independent blind case units.

### Walnut — Halabja–Hawraman field image dataset (Mendeley Data, DOI 10.17632/b67kf865yr.3)
URL: https://data.mendeley.com/datasets/b67kf865yr
- Version 3 published 22 September 2026; 3,771 standardized 512×512 RGB images captured outdoors in natural orchards in the Hawraman–Halabja region of Iraqi Kurdistan during summer 2025.
- Four classes: *Eriophyes tristriatus* blister mite (848), healthy (1,032), *Macrophomina phaseolina* charcoal rot/necrosis (800), and *Stephanitis pyri* pear lace bug (1,091).
- Dataset description says labels were verified by expert visual inspection in collaboration with certified agricultural extension specialists; CC BY 4.0 is declared.
- **Promising Silver candidate, not Gold:** diagnostic validation appears visual rather than lab-based; inspect files, source-tree/orchard grouping, class definitions, expert protocol and duplicate groups before blind use. Taxon-to-symptom label validity (especially *M. phaseolina* as a leaf diagnostic category) must be checked against underlying plant-pathology evidence.
- It does not cover walnut bacterial blight Xaj or O. leptostyla anthracnose, so it does not close the main pathogen differential.

### Walnut — Ophiognomonia brown-spot severity dataset candidate (Wei et al. 2025)
Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC12532251/
- Field-collected walnut leaf brown-spot images are described, with severity grades; the article states brown spot is caused primarily by *Ophiognomonia leptostyla* in the study context.
- Open-access article is CC BY, but **the raw image collection's public download, license, case-level expert/lab labels, and tree/orchard split independence were not established in this pass**. Treat as reference-only pending data availability/supplement verification.
- Potentially useful for a focused anthracnose severity evaluation if actual case-level data and provenance are made accessible.

Do not fill quotas with generic web images, studio photos or disease-folder labels. Walnut now has plausible field-source leads, but no dataset is yet approved for the sealed Gold set.

### Important dataset-wide caution
The existence of a CC BY record does not automatically establish that all underlying third-party images are rights-cleared; inspect the data files, attribution, terms, authorship and any exceptions before reuse. Dataset paper labels are not a substitute for case-specific diagnostic evidence. Dataset acquisition is not yet performed by this protocol.

## 7. Minimum intake checklist

A candidate is not admitted to the sealed test until all required items pass:
- [ ] actual source and version read; license and attribution verified;
- [ ] host/crop and tissue scope match the question;
- [ ] field setting and image provenance documented;
- [ ] reference label evidence class assigned and reviewer method recorded;
- [ ] case unit defined (tree/orchard case, not each correlated image);
- [ ] duplicates, related images and source-level leakage grouped;
- [ ] blind key separated from case prompt and protected from retrieval;
- [ ] metadata stripped of answer-revealing names and paths;
- [ ] reviewer disagreement adjudicated or case demoted to Silver;
- [ ] exclusion and qualification decisions logged.

## 8. Current readiness statement

**Ready to begin dataset qualification and assemble a pilot; not yet ready to claim that a blind test has been completed.** The grape and citrus records above are promising candidates but have not yet been ingested or independently audited at image/case level. Olive is weaker, and walnut currently lacks a qualifying dataset in this search pass. L4 remains unearned until a sealed unseen evaluation is run against independently defensible references; L5 requires expert-confirmed regional field validation.

## Sources read for this protocol
- Tardif, “An expertized grapevine disease image database focused on Flavescence dorée and its confounding diseases,” Mendeley Data v1, DOI 10.17632/3dr9r3w3jn.1, CC BY 4.0: https://data.mendeley.com/datasets/3dr9r3w3jn/1
- Siam et al., “Large-Scale Lemon Leaf Disease and Pest Image Dataset from Bangladesh,” Mendeley Data v1, DOI 10.17632/8d9fv6kpt3.1, CC BY 4.0: https://data.mendeley.com/datasets/8d9fv6kpt3/1
- “Field-Based Citrus Leaf Disease Image Dataset,” Lanfrica record for Mendeley Data szsms728jf, CC BY 4.0 catalog entry: https://lanfrica.com/en/record/field-based-citrus-leaf-disease-image-dataset
- Alshammari et al. (2022), “Olive Disease Classification Based on Vision Transformer and CNN Models,” Computational Intelligence and Neuroscience, DOI 10.1155/2022/3998193: https://pmc.ncbi.nlm.nih.gov/articles/PMC9357740/


## Direct archive qualification update — dossier 27 (2026-12-11)

Dossier 27 supersedes catalog-only qualification assumptions above where the exact archive has now been inspected. Direct ZIP audit found:
- walnut v3: 51 exact-duplicate groups (52 excess images), all duplicate groups cross class folders; the archive lacks tree-case metadata. This dataset is not suitable as Gold and does not cover walnut Xaj or O. leptostyla.
- Morocco citrus v4: 610 unique image hashes but 22/610 metadata paths do not resolve after normalizing directory order; metadata split counts disagree with archive split counts; five of 14 Tree_IDs and 14 Leaf_IDs cross splits. It is exploratory Silver only, not tree-independent Gold.
- Olive Khaos CCZero: 3,400 JPGs; 84 exact-duplicate groups (94 excess images), including 24 groups across train/test. The provided split is contaminated; use only after deduplication and retain lack of tree-grouping caveat.
- Grapevine Mendeley v2: field expert vine-scale labels and CC BY 4.0, but 36 duplicate excess JPGs and case/tree grouping remains unverified; Silver candidate.
- Bangladesh lemon Mendeley v3: expert-reviewed 17,586 image-level categories, but detached leaves are photographed against plain white backgrounds; reference-only for natural field scenes and Silver only for controlled visual symptom recognition.

No blind diagnosis has yet been run. Current pilot designation is Silver/reference-source exploratory only; no dataset is admitted to Gold. See [27 — Direct archive intake and dataset quality audit](27-direct-archive-intake-and-dataset-quality-audit-2026-12-11.md) for counts, archive SHA-256 digests and source boundaries.


### GVLiD vineyard field leaf source added — dossier 27 update

A stronger grapevine leaf-image candidate is now documented: GVLiD v5 (Mendeley Data DOI 10.17632/wkymf8bhcg.5; CC BY 4.0), with 3,477 high-resolution images, expert category verification and reported inter-/intra-rater κ 0.86/0.92. It includes vineyard in-situ and neutral-grey ex-situ photos and reports 34 vineyard collection sites.

Direct HF row-metadata audit found 28 vineyard IDs in the mirror, one capture date on all 3,477 rows that conflicts with the paper's July–November 2023 collection period, near-even lighting/weather category distributions, and conflicting class counts between article prose, HF card and mirror rows. Leaf/tree case identifiers and per-image lab confirmation are not documented. This makes GVLiD a **strong Silver candidate for vineyard-grouped exploratory blind leaf reasoning**, not Gold. If a pilot case pack is assembled, case labels must be tied to the exact image-row snapshot and the suspicious environmental metadata must be omitted from case prompts. See dossier 27.


## Subsequent execution status — dossiers 28–29 (2026-12-11)

A 20-case GVLiD v5 Silver exploratory pack was assembled, duplicate-screened, and subjected to a semi-blind visual reasoning batch. The answer key was withheld until all responses were submitted, but the source dataset and category set were already known in the same conversation; therefore this was **semi-blind, not a fully independent blind Gold test**. Results: top-1 reference-label match 11/20 (55%), top-3 14/20 (70%), macro F1 ≈0.50. Leaf Blight top-1 recall was 0/5 and was mostly confused with Healthy. The pack is now unlocked development material. See dossiers 28 and 29. The four-crop blind test remains incomplete; no L4/L5 claim is warranted.

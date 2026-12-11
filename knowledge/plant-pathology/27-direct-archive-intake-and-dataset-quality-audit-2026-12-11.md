# 27 — Direct archive intake and dataset quality audit (2026-12-11)

**Purpose:** move candidate datasets from catalog-only descriptions to file-level qualification for the four-crop blind evaluation. This is a data-quality and knowledge-phase artifact. No model/runtime/code/weights/training or model integration changed. At the time of initial archive intake, no diagnostic test had yet been run; dossier 29 records the subsequent semi-blind GVLiD grape pilot.

## Summary decision

None of the audited datasets is admitted as a sealed Gold test set yet. Several are useful Silver or reference-only candidates, but duplicate contamination, group leakage, weak diagnosis granularity, or non-in-situ image capture prevents an unqualified independent field-validation claim.

| Crop/source | Current version and license | Direct archive inspection | Current qualification decision |
|---|---|---|---|
| Grapevine — Tardif et al., expertized FD/confounder dataset | Mendeley v2; CC BY 4.0; DOI 10.17632/3dr9r3w3jn.2 | Metadata lists 1,483 JPG, 744 JSON annotation files and 128 PNG masks. File SHA metadata shows 1,447 unique JPG hashes (36 duplicate excess), 744 unique JSON and 128 unique masks. Dataset describes field proximal sensing and vine-scale expert diagnoses entered in-field; five varieties over 2020–21. | **Silver candidate** for FD/ESCA/confounder differential. Exact duplicate images need removal; vineyard/tree group independence and the source-level diagnosis evidence per selected case still need audit. Not a general grape leaf disease benchmark. |
| Citrus — Morocco field-based dataset | Mendeley v4; CC BY 4.0; DOI 10.17632/szsms728jf.4 | Downloaded 610 images (573 JPG, 37 PNG) and metadata CSV; all 610 image SHA hashes unique. Actual archive split is train 424 / val 93 / test 93. Metadata CSV split counts are train 440 / val 78 / test 92. After rearranging CSV path components to match the archive layout, only 588/610 paths resolve; 22 do not. Tree_ID appears across splits for 5 of 14 trees; 14 Leaf_IDs are shared across splits. | **Silver candidate for exploratory image-level testing only; not a sealed tree-independent Gold set.** Metadata/split discrepancy must be resolved; current split leaks tree and leaf groups. Four visual classes are Apparently Healthy, California red scale-like signs, Greasy spot-like symptoms and Greening-like symptoms; labels are visual categories, not automatically pathogen-confirmed. |
| Walnut — Halabja–Hawraman original field image dataset | Mendeley v3; CC BY 4.0; DOI 10.17632/b67kf865yr.3 | Downloaded 3,771 JPGs. Folder counts: Eriophyes tristriatus 848; healthy 1,032; Macrophomina phaseolina 800; Stephanitis pyri 1,091. 3,719 unique SHA hashes; 51 duplicate groups with 52 excess images. **All 51 exact duplicate groups span different class directories**, so identical pixel files receive conflicting labels. EXIF has no capture-date or GPS fields; no tree-level case metadata in archive. | **Not Gold; reject conflicting duplicate groups and keep reference-only/low Silver for limited pest/visual-syndrome exploration.** Does not cover the key walnut Xaj bacterial blight or Ophiognomonia leptostyla brown spot differential. The expert visual label assertion is not lab confirmation. |
| Olive — Khaos UMA CCZero archive (same 3,400-image distribution as the Denizli/Turkey dataset) | CKAN catalog declares CCZero; source metadata is sparse | Downloaded 3,400 JPGs, 800×600. Counts: train Healthy 830, Peacock spot 1,200, Aculus olearius 690; test Healthy 220, Peacock spot 260, Aculus olearius 200. 3,306 unique hashes, 84 duplicate groups, 94 excess copies; **24 exact duplicate groups cross train/test**; no cross-class duplicates. No EXIF or orchard/tree grouping metadata. Khaos record itself gives only class scope; provenance is cross-identified from the public source descriptions as Denizli, Turkey, spring/summer collection, engineer-assisted labels. | **Silver candidate only after exact train/test duplicates are removed.** No case/tree grouping and no lab-confirmation record. Do not use the supplied test split as an independent benchmark. |
| Citrus — Bangladesh lemon dataset | Mendeley v3; CC BY 4.0; DOI 10.17632/8d9fv6kpt3.3 | Public API current version reports 17,586 image files, 18 image-level categories and expert review; four farm locations and collection dates are stated. Images are described as individual leaves photographed against a plain white background after collection, despite field/farm collection; this is not in-situ canopy imagery. Tree/leaf grouping metadata has not been established. | **Reference-only for natural field testing; Silver candidate for controlled leaf-symptom visual reasoning.** Stronger class breadth, but detached/white-background acquisition and unverified independent case grouping limit the field test claim. |
| Walnut — Wei et al. 2025 *O. leptostyla* brown-spot severity data | Open-access paper CC BY; raw dataset access is stated “available by authors” without direct download | Paper describes 5,120 field images from Tarim University orchard (Xinjiang), three cultivars, two plant-protection specialists, and expert agreement; raw image data not directly available from the record in this pass. | **Promising Gold-source lead, not ingested/admitted.** Requires author-provided data and metadata. No outreach/request was sent. |

## Archive integrity checks and reproducible digests

The following SHA-256 values identify the exact downloaded ZIP archives audited in this pass. The archive bytes were temporary audit material on the cloud box and are not being committed to GitHub.

- Walnut Halabja–Hawraman Mendeley v3 ZIP (737,256,491 bytes): `3c7b0232335196c329e017ba25ad34e2351e3efd23843b62db5496ed740f412e`
- Morocco citrus Mendeley v4 ZIP (489,812,927 bytes): `457036da71f296f977eceb03fd8c339ca955338e83541c61f59d9d348f332c8b`
- Olive Khaos CCZero ZIP (100,109,367 bytes): `d6b5007e080295f7b478156e966616e363d132d9758751dfa09ee287bd32210b`

## Label semantics and evidence boundaries

- Dataset folder labels are the dataset's own reported labels, not labels independently established by this audit.
- “Expert visual review” can support a symptom/organism-associated label but does not automatically establish causal lab confirmation.
- “Greasy spot-like”, “Greening-like”, “red scale-like signs” and visually classified pest categories retain the “-like” or visual category boundary; do not upgrade them to definitive causal diagnoses.
- The olive Khaos CCZero catalog license applies as declared by that catalog; underlying provenance is thin and no tree grouping is documented.
- The Bangladesh lemon source says field/farm collection but also says leaves were photographed against plain white backgrounds. For natural canopy realism, that is a reference-image source, not a field-symptom scene.
- The grape dataset's vine-scale diagnosis is an expert field scouting annotation; a single leaf image or crop does not necessarily carry the same diagnostic sufficiency as the whole-vine case. Use case-level context and preserve this scope.

## What can proceed

1. Keep candidate source labels and answers sealed from the diagnostic prompt; create opaque case IDs and remove class-bearing filenames, folder paths and EXIF.
2. Use only exact-deduplicated images; where case/tree identifiers exist, split/group by them. Morocco citrus requires resolving the 22 CSV-path mismatches and split-count disagreement before relying on its metadata.
3. The first pilot can be described as **Silver/reference-source exploratory blind reasoning**, not a Gold benchmark. Report image count, source, case-unit limits, excluded duplicates and confidence/abstention; no score is to be called “field validation.”
4. Walnut coverage is currently insufficient for a balanced blind differential focused on Xaj and *O. leptostyla*. The Tarim dataset is the most promising documented lead, but access is author-mediated.
5. No training, model/runtime changes, integration, or new crop scope. The next milestone remains sealed case-pack assembly and then the blind reasoning batch.

## Source records reviewed

- Mendeley Data v2, grapevine expertized field database: https://data.mendeley.com/datasets/3dr9r3w3jn/2
- Mendeley Data v4, Morocco citrus field-based visual dataset: https://data.mendeley.com/datasets/szsms728jf/4
- Mendeley Data v3, Halabja–Hawraman walnut original field images: https://data.mendeley.com/datasets/b67kf865yr/3
- Khaos UMA / ISI2A2, Olive leaf diseases (CCZero): https://khaos.uma.es/isidros-opendata/dataset/enfermedades-hoja-de-olivo
- Khaos CKAN package API record: https://khaos.uma.es/isidros-opendata/api/3/action/package_show?id=enfermedades-hoja-de-olivo
- Mendeley Data v3, Bangladesh lemon dataset: https://data.mendeley.com/datasets/8d9fv6kpt3/3
- Wei, Zeng & Zheng (2025), walnut brown spot severity dataset paper and data availability: https://doi.org/10.3389/fpls.2025.1641677
- Alshammari et al. (2022), 3,400 olive leaves / engineer-assisted classes: https://pmc.ncbi.nlm.nih.gov/articles/PMC9357740/
- Kaggle mirror describing Denizli origin and class distribution (used for source cross-identification, not as license authority): https://www.kaggle.com/datasets/habibulbasher01644/olive-leaf-image-dataset


## Additional grapevine source qualification — GVLiD v5 and HF row-metadata audit (2026-12-11)

**Source:** Gayakwad et al., *Scientific Data* 13, 1203 (2026), DOI 10.1038/s41597-026-07431-9; Mendeley Data v5, DOI 10.17632/wkymf8bhcg.5; CC BY 4.0. Mendeley record describes one RAR containing 3,477 1080×1080 JPGs (about 902 MB). A public Hugging Face mirror exposes the rows and image assets; the mirror commit inspected was `3383907d99ac7d5d9d3d1ce37cd9c40e8066c1f1`.

- Paper describes acquisition from 34 vineyards in Tasgaon, Sangli district, Maharashtra, India, July–November 2023; field/in-situ and neutral-grey ex-situ capture; one viticulture expert with 18+ years verified each leaf category. A random 200-image subset was reannotated by a second expert and the same expert after four weeks; reported Cohen κ: inter-rater 0.86 (95% CI 0.82–0.90), intra-rater 0.92 (95% CI 0.89–0.95); disagreements were adjudicated by consensus. The paper does not report pathogen laboratory confirmation for each image.
- Dataset-server audit retrieved all 3,477 rows. The mirror lists 28 vineyard identifiers, not the paper's 34 vineyard sites; each of the four classes appears in all 28 identifiers. This allows a vineyard-grouped sample design, though the leaf/tree unit is not explicitly identified.
- **Metadata inconsistency:** all 3,477 mirror rows carry the same capture date (2023-06-15), while the paper describes acquisition July–November 2023. Weather and lighting values each appear in near-even thirds across three categories. Treat exact per-image capture time/weather/lighting as unverified metadata, not reliable case evidence.
- **Class-count inconsistency:** mirror rows counted Black Rot 809, Esca 888, Healthy 1,109, Leaf Blight 671 (3,477 total). The article's class-count prose lists 809, 888, 1,109 and 672 (sum 3,478); the HF card overview also reports a different split of Black Rot/Leaf Blight counts. The case pack must bind labels to the exact row/image snapshot and key, not to the summary counts in the paper.
- Paper describes removal of 100 near-duplicates by perceptual hashing before release; exact image-level duplicate audit of the mirror was not performed across all 3,477 images in this pass. Both leaf sides are photographed, so potential same-leaf paired views remain a case-unit issue absent leaf IDs.
- **Decision: strong Silver candidate for a vineyard-grouped exploratory blind grape leaf test.** It is materially stronger for natural leaf scenes and expert-label reliability than the older whole-vine FD dataset, but class-count/metadata contradictions, ex-situ images, lack of leaf/tree identifiers and absence of case-level lab confirmation keep it out of Gold.

Source URLs:
- Mendeley Data v5: https://data.mendeley.com/datasets/wkymf8bhcg/5
- Dataset paper: https://www.nature.com/articles/s41597-026-07431-9
- HF mirror metadata and rows: https://huggingface.co/datasets/Project-AgML/gvlid_grapevine_leaf_disease


## Post-intake execution addendum — dossiers 28–29 (2026-12-11)

After this archive audit, a 20-image GVLiD vineyard-grouped Silver pilot was assembled and tested semi-blind. The key was opened only after the prediction batch. The result (top-1 55%, top-3 70%, macro F1 ≈0.50) and the main Leaf Blight/Healthy confusion are documented in dossier 29. This does not alter dataset grades: GVLiD remains Silver, no Gold dataset was admitted, and the four-crop evaluation is still incomplete. The grape v1 pack is unlocked development material now; use a new case batch for future blind evaluation.

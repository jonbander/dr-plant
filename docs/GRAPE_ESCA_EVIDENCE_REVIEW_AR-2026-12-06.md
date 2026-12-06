# Dr.Plant — French and Mediterranean grapevine Esca evidence review

**Review date:** 2026-12-06  
**Scope:** Esca / grapevine trunk disease, cultivar and climate context, field RGB imagery, multispectral imagery, and implications for Dr.Plant.  
**Status:** Research integration only. No new model training, weight modification, or production activation.

## Executive decision

The strongest actionable image source found is the French expertized grapevine disease dataset by Tardif et al. (2023): 1,483 RGB vine images from five cultivars and 14 vineyard blocks, with expert field diagnosis at vine level and symptom-level annotations. It is a **high-priority Phase 0 candidate**, not yet a training-approved dataset.

The 2026 Plant Disease paper with 493 vineyards is epidemiological evidence, not an image collection. The publisher explicitly reserves AI-training rights. Its findings may guide a human-readable, separately calibrated epidemiological context layer, but neither its text nor supplementary data may be used for model training without permission.

The Italian multispectral dataset (172 captures, six bands) is useful as a separate research modality, not as a direct replacement for phone RGB imagery.

**No training is authorized by this review.** The existing Phase 0 fail-closed gate remains in force.

## 1. Highest-priority field image candidate — Tardif et al. (2023)

- Article: https://doi.org/10.1016/j.dib.2023.109230
- Dataset DOI: 10.17632/3dr9r3w3jn.2
- Dataset, current Mendeley version 2: https://data.mendeley.com/datasets/3dr9r3w3jn/2
- License: CC BY 4.0 is stated for the open-access article and dataset record; preserve attribution and re-check current record terms before reuse/redistribution.
- Geography and acquisition: Nouvelle-Aquitaine, France; 2020–2021; 14 vineyard blocks; five cultivars (Cabernet Sauvignon, Cabernet Franc, Merlot, Ugni Blanc, Sauvignon Blanc).
- Total: 1,483 RGB vine images, acquired at approximately 1–2 m using a mounted industrial camera and flash.
- Vine-level labels: field experts assigned the diagnosis/stress category for the photographed vine.
- Symptom-level labels: 744 images have leaf bounding boxes in three classes: Esca symptomatic leaves, Flavescence dorée symptomatic leaves, and confounding leaves.
- Additional labels: 110 images include shoot/bunch annotations; 128 masks cover symptomatic shoots and bunches.
- Critical limitation: this is a deliberately difficult stress/disease collection. Vines were selected because they showed Flavescence dorée, Esca, or confounding symptoms. It is **not** a healthy-vs-diseased dataset and does not supply a broad healthy baseline. Field expert diagnosis is not identical to laboratory pathogen confirmation.

**Proposed use after Phase 0:** task-specific leaf-symptom detection and a differential head (Esca-like / FD-like / confounder / unknown), preserving the distinction between vine-level expert field labels and leaf-level visual annotations. Do not collapse every confounder into healthy.

## 2. Epidemiological and cultivar evidence

### Etienne et al. (2026): 493 vineyards, 10 cultivars, 2003–2022

- DOI: https://doi.org/10.1094/PDIS-01-25-0228-RE
- Journal: Plant Disease; first published 31 March 2026.
- The study models annual Esca foliar-symptom incidence across 493 French vineyards and 10 cultivars over 20 years.
- Reported associations include soil wetness index and evapotranspiration during active growth; mean-temperature effects differ between dormancy and active growth; current-year climate generally has greater influence than the preceding year, conditional on the succession of wet and dry years.
- **Not an image dataset.** No image archive was identified in the publisher record reviewed.
- **Rights restriction:** the publisher states all rights reserved, including text/data mining and AI training. Do not train on the article text or supplementary data without permission.

**Dr.Plant use:** retain a bibliographic reference and use the findings only to motivate an optional epidemiological context layer. Do not treat weather as proof of Esca, do not create image labels from weather, and do not port French coefficients or thresholds to the Syrian coast without local calibration.

### Etienne et al. (2024): 2,082 plots, 36 cultivars, 20 years

- DOI: https://doi.org/10.1111/ppa.13975
- Consolidated French regional surveillance records from 13 wine regions for 2003–2022.
- Reported average annual Esca prevalence was about 74% of plots, with mean incidence around 3.1%; plot age showed a nonlinear association, with 10–30-year-old plots more susceptible depending on cultivar.
- This is regional epidemiology, not a photo dataset. It may overlap in source surveillance with the later 493-vineyard analysis; do not count the two as independent image datasets or independent replications without checking source records.

### Gastou et al. (2024): 46 cultivars in a common garden

- DOI: https://doi.org/10.20870/oeno-one.2024.58.2.8043
- Open access, CC BY 4.0.
- 1,840 vines across 184 subplots and 46 cultivars; field monitoring from 2017–2023.
- Mean annual foliar-symptom incidence varied from 0% to 26% between cultivars. Four cultivars did not express symptoms during the seven-year observation window, while several exceeded 20% mean annual incidence.
- Symptom incidence and severity are different outcomes; severity was not a reliable proxy for incidence.
- A correlation with carbon-isotope discrimination (a proxy for water-use efficiency) was reported; phenological stages and nitrogen status were not significant predictors in this experiment.

**Dr.Plant use:** optional cultivar and vine-age context, never hard-coded resistance/immune labels. A cultivar with zero symptoms in this particular study is not proven immune. If cultivar is unknown, omit the feature rather than guessing.

## 3. Secondary sensing and physiological studies

### Saccuti et al. (2025): Italian multispectral dataset

- Article: https://doi.org/10.1016/j.dib.2025.111712
- Dataset: https://zenodo.org/records/14936376
- DOI: https://doi.org/10.5281/zenodo.14936376
- Zenodo license: CC BY 4.0.
- 172 multispectral image captures, six spectral bands, three Lambrusco cultivars (Ancellotta, Marani, Salamino), from two vineyards in Correggio, Italy; archive approximately 4.8 GB.
- Includes raw/processed imagery, calibration images, health-condition annotations and Python examples.

**Dr.Plant use:** keep as a separate, secondary modality candidate. Do not mix six-band tensors with the RGB phone model unless band alignment, radiometric calibration, preprocessing and a separate inference path are validated. Its capture count is small relative to a broad field RGB dataset.

### Ouadi et al. (2021): sap-flow changes before foliar expression

- DOI: https://doi.org/10.3389/fpls.2021.695846
- In two growing seasons in Bordeaux, sap flow/transpiration in Esca-symptomatic vines was reported to be approximately 40–50% lower than controls around two weeks before visible foliar symptoms.
- This is physiological sensor evidence, not an image-only signal. It supports the idea that visible leaf symptoms may lag internal vine dysfunction; it does not mean a phone image can infer sap flow.

### Ouadi et al. (2019): hydraulic effects and fluctuating symptoms

- DOI: https://doi.org/10.1371/journal.pone.0222586
- Small, controlled Bordeaux study (eight selected vines) found lower sap-flow density in Esca-affected vines and documented changing foliar expression across years.
- Use as mechanistic context only; the small sample is not a basis for a general diagnostic threshold.

## 4. Existing dataset that remains blocked

### Alessandrini et al. (2021): Mendeley Esca/Healthy dataset

- Article: https://doi.org/10.1016/j.dib.2021.106809
- Dataset: https://data.mendeley.com/datasets/89cnxc58kj/1
- Dr.Plant's prior audit recorded 1,770 images and a perfect camera/class confound: Healthy images came from cam3 while Esca images came from cam1/cam2.
- **Decision unchanged:** blocked for current training. Do not reopen based only on the new literature; it needs a defensible camera-balanced design and independent plant/site evaluation.

## 5. Model design changes recommended

1. **Separate image evidence from epidemiological context.** The image branch estimates visible symptoms; a separate context layer may use cultivar, vine age, phenological stage and weather when available. Missing context must remain unknown, not be imputed as a diagnosis.
2. **Use multi-organ evidence where available.** Expert diagnosis uses vine-level context and leaves alone can be confounded. Retain leaf, shoot, bunch and whole-vine annotations as separate targets.
3. **Use explicit differential classes.** For the French field candidate, retain Esca-like leaves, FD-like leaves, confounding leaves and unknown/out-of-scope. Do not turn all confounders into healthy.
4. **Represent temporal fluctuation.** A vine may express foliar Esca symptoms in one year and not another. A single symptom-free photograph must not be labelled healthy solely because no symptoms are visible.
5. **Condition on cultivar only when known.** Use cultivar as a weak prior, never as a deterministic susceptibility or immunity label.
6. **Keep RGB and multispectral modalities separate.** The Italian six-band dataset requires its own calibration and evaluation pipeline.
7. **Preserve abstention.** A low-quality image, unfamiliar cultivar, unrepresented stress or conflicting multi-organ pattern should produce uncertain/needs expert review, not a forced Esca label.

## 6. Phase 0 work required before any training

- [ ] Download the French Mendeley v2 archive to controlled research storage; do not place the large binary archive in Git.
- [ ] Save the source page, license text, version, retrieval date, archive size and SHA-256 in the GitHub evidence register.
- [ ] Inventory all image and annotation files; reconcile the published 1,483 / 744 / 110 / 128 counts.
- [ ] Parse annotation JSON and build an image-level manifest with original source path, vine/plot/block, year, cultivar, annotation type and labels.
- [ ] Determine whether repeated views of a vine exist; group them by vine and block before splitting.
- [ ] Audit exact SHA-256 duplicates, pHash near-duplicates, image crops and overlap against existing Dr.Plant grape datasets.
- [ ] Test class/source/camera/variety/year imbalance; do not allow source signatures to become shortcuts.
- [ ] Review a stratified sample of vine-level and symptom-level labels with an independent viticulture expert.
- [ ] Define a block/site-disjoint validation split and preserve a separate external evaluation set.
- [ ] Only after the above, submit a signed Phase 0 profile and manifest to the existing fail-closed training gate.

## 7. Explicit status after this review

- Literature search and synthesis: completed for the sources listed here; this is a targeted review, not a claim that all Esca literature has been exhausted.
- French 1,483-image dataset: identified and rights-reported CC BY 4.0; **not downloaded, hashed or image-audited**.
- Italian 172-capture multispectral dataset: identified and Zenodo CC BY 4.0; **not downloaded or band-audited**.
- 493-vineyard Plant Disease study: reference-only; no image dataset identified; publisher AI-training restriction recorded.
- Existing 1,770-image Alessandrini Esca dataset: remains blocked by camera/class confounding.
- Model weights/training: unchanged; no new training performed; production model remains disabled.

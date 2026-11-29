# Evidence and limits of the current workflow

The current camera workflow measures coarse HSV color proportions, estimates green-like pixels, and applies basic photo-quality gates. These are image statistics, not plant pathology features. Background foliage, shadows, pesticide residues, leaf age, nutrient disorders, and camera white balance can change the measurements.

The software intentionally does not map these measurements to a pathogen name and does not infer crop species from color.

## Why no disease classifier is enabled

A disease classifier must be trained and independently evaluated on representative field photographs. A 2026 cross-domain study found a 67.7 percentage-point accuracy drop when a model moved from controlled PlantVillage imagery to field-sourced PlantDoc images, while mean confidence remained 79.76%. This demonstrates why confidence scores and laboratory dataset accuracy cannot establish field reliability.

Reference: https://doi.org/10.3389/fpls.2026.1826962

## Symptom references for future expert-reviewed content

- Grapevine downy mildew: https://ipm.ucanr.edu/agriculture/grape/downy-mildew/
- Grapevine powdery mildew: https://ipm.ucanr.edu/agriculture/grape/powdery-mildew/
- Other grape leaf spots: https://apps.extension.umn.edu/garden/diagnose/plant/fruit/grape/leavesspots.html
- Citrus leafminer: https://ask.ifas.ufl.edu/publication/IN165
- Citrus disease symptom guide: https://ask.ifas.ufl.edu/publication/CH159

## New research leads reviewed on 15 November 2026

- **Grape bunch powdery mildew severity dataset (Morocco):** 2,068 in-situ bunch photographs with four image-level visible-severity grades, published 13 October 2026. The Mendeley record lists CC BY 4.0. Source: https://data.mendeley.com/datasets/z2f3vdc6nh/1. It is a candidate for a separate bunch-level task, not a leaf classifier. The labels describe visible symptoms; they are not stated to be laboratory-confirmed infection measurements. The dataset comes from one vineyard and one season.
- **Citrus tristeza virus in Syria:** a peer-reviewed 2008 first report describes a 2006 survey and serological testing in citrus-growing locations in Latakia (including Jableh) and Tartous. Source: https://apsjournals.apsnet.org/doi/10.1094/PDIS-92-10-1468C. This is a historical regional record, not evidence of current prevalence or an individual tree's infection. Laboratory testing is required.
- **Grapevine dead-arm in southern Syria:** a 2025 paper reports isolation of Phomopsis viticola from symptomatic grapevine samples collected in Sweida during 2020–2022. Source: https://www.arabjournalpp.org/article/2025/02/4675/. Sweida is not the Syrian coast; this does not confirm coastal occurrence. Taxonomic synonymy with Diaporthe ampelina should be checked against current authoritative taxonomy before merging records.
- **GVLiD 2026 descriptor:** the 3,477-image grape leaf dataset has a peer-reviewed Scientific Data descriptor with field collection and metadata details: https://www.nature.com/articles/s41597-026-07431-9. It is already indexed in the knowledge base; no duplicate dataset entry was added.

All datasets remain candidates, not integrated training data. No image files were copied, no dataset was downloaded or independently audited, and no model was trained in this update.

## Not yet validated

No expert-labelled Syrian coastal image dataset, independent test set, calibration report, or official Syrian pesticide-registration source is included. This release must not advertise diagnostic accuracy, disease certainty, or locally approved pesticide rates.

- **North Portugal grapevine leaf field dataset (2026):** 5,267 field RGB images across five classes (healthy, downy mildew, powdery mildew, Esca complex, erineum mite), collected at four vineyard sites during the 2024 and 2025 growing seasons. The paper reports natural vineyard lighting, smartphone acquisition, and a second reviewer for final annotation quality control. Zenodo record: https://zenodo.org/records/17343473; DOI: https://doi.org/10.5281/zenodo.17343473. The article is CC BY 4.0, but the Zenodo dataset record's own license and archive terms still require direct verification before download/reuse. This is a high-priority candidate for a leaf-only baseline; it is not Syrian coastal data and transfer must be tested independently. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13098524/.


- **HERMOS audit clarification (Turkey):** the original 2022 paper reports 492 images and 13,913 Pascal VOC annotations. A 2026 CC BY 4.0 study reports retaining 491 source images and 13,765 regions after its own audit/filtering. These are different reporting scopes; inspect the actual Mendeley Version 2 archive before selecting the training manifest. Sources: https://doi.org/10.1177/01655515221091892 and https://pmc.ncbi.nlm.nih.gov/articles/PMC13667579/.

## Model-training status and gate

The Mediterranean scope now includes field datasets from northern Portugal and western Turkey, but no training run has been performed. Before training, download only datasets whose repository-level and file-level reuse terms are verified; audit archive integrity, labels, duplicates, class balance, and site/date metadata. Keep leaf, bunch, and fruit tasks separate. Prefer group-based splits by vineyard/site and season over random image splits to reduce leakage. The first baseline should be reproducible and report per-class precision/recall/F1, macro-F1, confusion matrix, and a fixed independent test result. Retrain only after newly audited data or corrected labels are added, and compare each run against the same held-out test set. No model should be promoted into the app until external coastal-Syria evaluation is available.


## Mediterranean source audit update — 15 November 2026

### North Portugal field grape-leaf dataset: provenance details

The 2026 *Data in Brief* paper describes 5,267 in-situ RGB images collected during the 2024 and 2025 growing seasons from four vineyard sites in northern Portugal: UTAD (Folhadela, Vila Real; 462 m), Casa de Mateus Foundation (Mateus, Vila Real; 475 m), the Polytechnic Institute of Viana do Castelo (Refóios do Lima, Ponte de Lima; 50 m), and a small-scale vineyard in Abaças (Vila Real; 566 m). The five reported class counts are healthy 1,122; downy mildew 1,006; powdery mildew 1,126; Esca complex 1,000; and erineum mite 1,013. Healthy leaves include Loureiro, Viosinho, and Malvasia Fina; other varieties are also mentioned at some sites, but symptomatic-leaf cultivar identity was not always reliable. Images were taken with a Redmi Note 12 Pro under natural field lighting, with original 3000×3000 and reduced 1024×1024 JPEGs; EXIF timestamps/exposure and GPS may be available. The acquisition and initial class assignment were performed by one operator, followed by independent second-review quality control.

Sources: https://pmc.ncbi.nlm.nih.gov/articles/PMC13098524/ ; https://doi.org/10.5281/zenodo.17343473

**License gate:** the article itself is CC BY 4.0. The Zenodo record's own Rights metadata and archive/file terms could not be independently confirmed in this review. These are not interchangeable. Therefore the dataset remains a candidate only: do not download, mirror, redistribute, or train on its images until the Zenodo record-level license and any file-specific restrictions are verified. No images were copied and no archive was downloaded in this update.

**Split warning:** keep vineyard site and acquisition-date groups together in validation/test partitions where possible. A random image split can put near-identical scenes or same-vineyard conditions across train and test and may exaggerate generalization to new vineyards. The Portuguese dataset is not evidence from the Syrian coast; a separate coastal-Syria external test is still required.

### 2025 European grape downy-mildew resistance monitoring

The FRAC 2026 CAA Working Group report summarizes 2025 monitoring data for *Plasmopara viticola*. It reports regional CAA-resistance frequencies in multiple French and Italian wine regions and moderate-to-high or heterogeneous findings in parts of Spain and Portugal. The report says the estimates are based on monitoring data supplied by industry participants and multiple laboratories using different sensitivity methods. This is a resistance-management reference, not a disease-incidence survey, not an image dataset, and not evidence of resistance in Syria. Source: https://www.frac.info/media/gplfgmfu/minutes-of-the-2026-caa-meeting-recommendations-for-2026.pdf

### Training status

No model training was performed in this update. The Portugal image archive remains behind a record-level licensing gate. Do not treat the paper's reported model scores as Dr Plant performance. The next valid training step is to confirm a reusable dataset license, obtain the permitted archive, inspect files/metadata and labels, detect exact and near-duplicates, and construct site/date-aware splits before training a reproducible baseline.


### HERMOS metadata count discrepancy (Turkey)

A new cross-check found inconsistent counts across sources: the Mendeley Data Version 2 landing page currently displays **914 images / 13,904 labels**; the original 2022 HERMOS paper reports **492 images / 13,913 labels**; and the 2026 independent audit reports **492 image/XML pairs, 13,904 parsed objects, 13,765 usable regions, and 491 retained source images** after excluding one image with no usable canonical object. These are different reported scopes and should not be collapsed into one count. The 2026 audit's retained subset is suitable as a reproducibility reference, but the actual downloadable archive still needs inspection to establish the exact files and source-image count for Dr Plant. Sources: https://data.mendeley.com/datasets/j4xs3kh3fd/2 ; https://doi.org/10.1177/01655515221091892 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC13667579/ .



## User-contributed grape and lemon field leads — 15 November 2026

The following five topics were supplied by a user familiar with local crop issues. They are recorded as **reported field leads**, not expert-confirmed diagnoses, prevalence claims, or training labels. No location, season, cultivar, specimen, or laboratory result accompanied the reports.

### Grapevine leaves

- **Spider mites (Tetranychidae):** UC IPM describes species-specific feeding patterns including yellow stippling, later necrosis, bronzing, leaf burn, and (for high populations of webspinning species) webbing. Different mite species produce different patterns; inspect leaf undersides with magnification and distinguish pest mites from predatory mites. Reference: https://ipm.ucanr.edu/agriculture/grape/webspinning-spider-mites/
- **Thrips (Thysanoptera):** UC IPM identifies grape thrips (*Drepanothrips reuteri*) and western flower thrips (*Frankliniella occidentalis*) as relevant grape pests. Feeding on emerging shoots can stunt shoots and cause leaf cupping or distortion in some conditions; fruit scarring is a separate symptom/task. Reference: https://ipm.ucanr.edu/agriculture/grape/thrips/


### Lemon / citrus leaves

- **Citrus leafminer (*Phyllocnistis citrella*):** larvae make shallow serpentine mines in young leaves; affected leaves can curl and become distorted. This is a citrus pest affecting lemon as well as other citrus. Reference: https://ipm.ucanr.edu/agriculture/citrus/citrus-leafminer/
- **Leaf yellowing/chlorosis:** nonspecific symptom with multiple possible nutritional, water, salinity, root, pest, and disease causes. It must remain a differential/symptom record rather than a single disease class until the cause is established.

### Implementation limits

These records are kept separate from image-training manifests. Do not promote them to `expert_confirmed` without documented review by a qualified reviewer, date, and method. For computer vision, distinguish visible symptom recognition (for example, a citrus leafminer serpentine mine) from causal diagnosis (for example, a particular nutrient deficiency). A yellow leaf alone is not a reliable label for a specific deficiency. Do not infer local prevalence or recommend pesticide products/rates from these references; regional registration and field validation are separate requirements.

References for grape pest symptoms: https://ipm.ucanr.edu/agriculture/grape/monitoring-insects-and-spider-mites/ ; https://ipm.ucanr.edu/agriculture/grape/thrips/ ; https://ipm.ucanr.edu/agriculture/grape/webspinning-spider-mites/


## Cross-tree nutrient deficiency and chlorosis reference

Nutrient deficiency is not specific to grapevine: it can affect many tree crops, including citrus and other fruit trees, as well as ornamental and landscape trees. The knowledge-base record has therefore been generalized from grape-only to `multiple_tree_crops`.

- **Important distinction:** yellowing is a symptom, not proof of nutrient deficiency. Nitrogen deficiency often causes more uniform paling of older leaves; iron or manganese problems may cause interveinal chlorosis on young leaves; magnesium and potassium patterns often begin on older foliage. These are broad clues, not universal rules.
- **Crop specificity:** symptom appearance, affected leaf age, nutrient thresholds and interpretation vary with tree species, cultivar, rootstock, soil, pH, season and climate. A pattern seen in citrus must not automatically be applied to olive, grape, stone fruit or another tree.
- **Differential causes:** unsuitable soil pH, salinity, waterlogging or drought, root injury/decay, pests, disease, nutrient imbalance and excess can resemble deficiency.
- **Evidence needed:** interpret symptoms in the context of the crop and site; soil testing and appropriately sampled leaf-tissue analysis are often needed before naming a specific deficient element or recommending fertilizer.

General and crop-specific references:
- UC IPM – Nutrient Deficiencies (woody plants and fruit/nut trees): https://ipm.ucanr.edu/home-and-landscape/nutrient-deficiencies/
- University of Maryland Extension – Nutrient Deficiency of Trees and Shrubs (updated 2026): https://www.extension.umd.edu/resource/nutrient-deficiency-trees-and-shrubs
- UC IPM – Common Nutrient Deficiency Symptoms: https://ipm.ucanr.edu/home-and-landscape/common-nutrient-deficiency-symptoms/
- UF/IFAS – Nutrition of Florida Citrus Trees: https://ask.ifas.ufl.edu/publication/SS670
- BC Tree Fruit Production Guide – Leaf Tissue Analysis and Interpretation: https://www.bctfpg.ca/horticulture/fruit-tree-nutrition/assessing-nutrient-requirements-in-fruit-trees-sampling-testing-and-interpretation/
- University of Delaware Extension – Identifying Nutrient Deficiencies: https://www.udel.edu/academics/colleges/canr/cooperative-extension/fact-sheets/identifying-nutrient-deficiencies-in-ornamental-plants/

This cross-tree reference does not mean that every nutrient disorder occurs in every tree species or that the same visual key applies to all trees. It is not a fertilizer prescription or a model-training label.

## User-contributed olive field lead — 15 November 2026

### Peacock spot / olive leaf spot (عين الطاووس)

The user identified peacock spot as an olive disease of interest. The record is classified as **reported**, not expert-confirmed; no location, cultivar, season, specimen, or diagnostic result was supplied.

- **Causal agent:** *Venturia oleaginea*; *Spilocaea oleagina* is a widely used synonym/anamorph name in extension literature.
- **Typical visible symptoms:** circular brownish to olive-green, gray, or dark spots, often developing concentric rings and a yellow halo. Symptoms are most often visible on the upper leaf surface. Severe/recurrent disease can cause yellowing and premature leaf drop, commonly more evident in the lower, humid canopy.
- **Favorable conditions:** rain, high relative humidity, prolonged leaf wetness, and mild temperatures. Infections may remain latent for an extended period, so visible symptoms can lag behind infection.
- **Diagnostic caution:** yellowing alone is not sufficient. Similar leaf discoloration can have other causes. Microscopic observation of fungal structures or appropriate laboratory testing can support confirmation; asymptomatic latent infection is harder to detect.

References:
- UC IPM – https://ipm.ucanr.edu/agriculture/olive/peacock-spot/
- Pacific Northwest Plant Disease Management Handbook (revision March 2026) – https://pnwhandbooks.org/plantdisease/host-disease/olive-olea-europaea-olive-leaf-spot-peacock-spot-peacocks-eye
- Updated scientific review (2022) – https://pmc.ncbi.nlm.nih.gov/articles/PMC9868462/
- RHS – https://www.rhs.org.uk/disease/olive-scab

This is a reference entry only. It is not a locally confirmed Syrian diagnosis, not a training label, and it does not provide pesticide or treatment recommendations.


## User-reported marginal leaf scorch field lead — 15 November 2026

The user described dry, brittle leaf edges and tips (choice 2: marginal/tip drying) and identified walnut and loquat as possible affected crops. This is recorded as a **reported symptom lead**, not as one named disease or a confirmed causal diagnosis.

- **Symptom name:** marginal leaf necrosis / leaf scorch. Leaf margins and tips become yellow-brown, dry and brittle; necrosis may extend inward.
- **Possible causes:** drought or restricted water uptake, hot/drying wind and heat, salinity or fertilizer-salt injury, nutrient imbalance, waterlogging/root damage/root rot, and some vascular pathogens. These causes can look alike.
- **Crop scope:** walnut (*Juglans* spp.) and loquat (*Eriobotrya japonica*) are the user-reported host leads. The available references support the general symptom differential and list environmental disorders for loquat, but do not establish that one specific cause is responsible in either crop.
- **Important distinction:** walnut blight typically begins as small dark-brown leaf specks with a yellowish-green halo and may affect flowers, shoots and developing nuts; do not merge this pattern with uniform marginal scorch.
- **Diagnostic caution:** do not infer *Xylella fastidiosa* or another pathogen from brown leaf margins alone. Consider whether symptoms affect one branch or the whole canopy, whether multiple species in the same area are affected, and recent irrigation, heat, salinity, fertilizer and spray history. Laboratory testing is needed for pathogen confirmation where indicated.

References:
- Washington State University Extension – https://hortsense.cahnrs.wsu.edu/fact-sheet/common-cultural-marginal-leaf-necrosis/
- UC IPM – https://ipm.ucanr.edu/home-and-landscape/leaf-scorch/
- Penn State Extension – https://extension.psu.edu/bacterial-leaf-scorch
- UC IPM – Loquat – https://ipm.ucanr.edu/home-and-landscape/loquat/
- Ask Extension – Loquat Leaf Browning (expert response, 21 February 2026) – https://ask.extension.org/kb/faq.php?id=924776
- UC IPM – Walnut Blight – https://ipm.ucanr.edu/home-and-landscape/walnut-blight/

This symptom entry is not a training label, locally confirmed diagnosis, or treatment recommendation.


## HERMOS archive audit preparation — 15 November 2026

The HERMOS Version 2 Mendeley landing page states CC BY 4.0 and currently displays 914 images and 13,904 annotations. The original dataset paper reports 492 source images and 13,913 annotations. A 2026 peer-reviewed follow-up reports 492 image/XML pairs, 13,904 parsed objects, 13,765 usable bounding-box objects, and 491 retained source images after its own filtering. These counts describe different reported scopes and must not be treated as interchangeable.

Sources:
- Mendeley Data V2: https://data.mendeley.com/datasets/j4xs3kh3fd/2
- Original HERMOS paper: https://doi.org/10.1177/01655515221091892
- 2026 HERMOS follow-up: https://pmc.ncbi.nlm.nih.gov/articles/PMC13667579/

A standard-library audit utility has been added at `scripts/audit-hermos.py`. After downloading and extracting the exact V2 archive, run:

```sh
python scripts/audit-hermos.py /path/to/extracted-hermos --out /path/to/audit-output
```

It creates a SHA-256 manifest and JSON report covering image/XML pairing, Pascal VOC object counts, bounding-box validity, class-object counts, orphan annotations, and exact-byte duplicates. It does **not** verify biological label correctness, visual near-duplicates, image-level licensing/provenance, or site/session identity. The manifest deliberately leaves provenance, expert review, group ID, and split fields unfilled.

**Current gate:** archive not yet downloaded or inspected in this repository workflow. Therefore no HERMOS images have been admitted to training, no split has been created, and no model has been trained. The CC BY 4.0 landing-page declaration is encouraging evidence, but archive-level attribution/provenance and exact-version checks remain pending. Do not use the landing-page's 914 figure as a verified source-image count.


## Lemon / citrus scab — reference-only record (15 November 2026)

- Causal agent for sour citrus scab: *Elsinoë fawcettii*.
- Typical signs: raised, rough, corky, wart-like lesions on young leaves and fruit; early lesions may be pale orange, pink or gray and darken; young leaves and fruit may become distorted.
- Distinguish this from citrus canker, melanose, leafminer galleries, gummosis and nonspecific chlorosis. A photograph alone may not resolve difficult cases; seek qualified plant-health or laboratory confirmation where needed.
- Do not confuse sour citrus scab (*E. fawcettii*) with sweet orange scab (*E. australis*).
- References: [UF/IFAS CH159](https://ask.ifas.ufl.edu/publication/CH159), [NSW DPIRD citrus field guide](https://www.dpird.nsw.gov.au/__data/assets/pdf_file/0008/1629467/Pests%2C-beneficials%2C-diseases-and-disorders-in-citrus.pdf), [UGA Extension B1520](https://extension.uga.edu/publications/detail.html?number=B1520).
- Evidence status remains `reference_only`; no current Syrian coastal specimen or expert confirmation was supplied.


## New dataset evidence and access status — 2026-11-25

- **FieldVitis v2 (Zenodo DOI 10.5281/zenodo.17307846):** the Zenodo API explicitly declares CC BY 4.0. The 555-image archive (Black rot 39, Esca 200, Leaf blight 158, Healthy 158) was downloaded and its MD5 matched the official record. It combines ESCA-dataset, PlantDoc-Dataset and Grape Disease; per-image upstream mapping and plant/site/session identifiers are absent. EXIF indicates strong class/source confounding (Healthy EXIF records all 2025-07-04; most Leaf_blight EXIF records 2024-10-27; Esca images have no EXIF). No diagnostic training until upstream mapping, independent groups and expert label review are resolved. Audit: [FieldVitis v2](../data/fieldvitis-v2-audit/README-AR.md).
- **Citrus disease dataset (Zenodo DOI 10.5281/zenodo.10450043):** the source record describes 1,944 shoot-selected images in Anthracnose, Canker and Leaf Miner classes. The record's Rights/License field does not state a reuse license. Local audit found 80 exact-duplicate groups (161 files), 1,863 unique hashes, no corrupt files and no verified plant/shoot/session IDs. Training is blocked pending written reuse permission, provenance and expert label review. Audit: [Citrus dataset v1](../data/citrus-disease-zenodo-v1/README-AR.md).
- **North Portugal 5,267-image grapevine field dataset (Zenodo DOI 10.5281/zenodo.17343473; article DOI 10.1016/j.dib.2026.112743):** the article describes four vineyard sites, five classes, timestamp-bearing filenames and retained EXIF metadata, but reports visually assigned labels rather than laboratory confirmation and uneven site/date/class coverage. The cited Zenodo API currently returns HTTP 410, so the archive and its dataset-level license cannot be verified. The article's CC BY license does not automatically establish the archive's reuse terms. Keep as a high-value lead only; do not train until access and dataset rights are restored.

## User-submitted lemon leaf phenotype: deformation plus color shift — 2026-11-24

Two user-supplied photographs show young lemon foliage with conspicuous leaf-shape distortion (curling, folding/cupping and uneven wrinkling) together with non-uniform green-to-yellow color variation. This is a **visual phenotype observation only**; the cause and disease status are unknown. Do not assign a pathogen, pest, or nutrient-deficiency label from these two photographs alone.

**Required Dr.Plant capability / evaluation item:** assess morphology and color jointly, not color alone. Preserve separate visual attributes for (1) leaf outline and symmetry, (2) margin deformation, (3) curling/cupping/folding, (4) surface texture and puckering, (5) vein pattern and distortion around the midrib, (6) spatial distribution of chlorosis/greening, and (7) leaf age / shoot context when available. Compare biotic causes (including citrus leafminer and other sap-feeding pests where characteristic signs are visible) with abiotic causes and normal young-leaf development. Keep symptom description separate from causal diagnosis; request clearer images of both leaf surfaces, the shoot and the whole plant when evidence is insufficient.

**Data handling:** retain the two original photographs as an unlabelled user-observation case, not as supervised training samples. They must not be added to a disease class or used as a test label until crop identity, context, and an expert-supported diagnosis are available. Add this phenotype to future evaluation sets as a challenge case for simultaneous shape distortion and color change, with an explicit unknown/abstain outcome permitted.


### Plasmopara V2 exploratory baseline (2026-11-25)

The Zenodo V2 record declares CC BY 4.0. Local extraction contains 280 originals (129 Disease, 151 Healthy) despite 281 claimed, plus 1,600 augmented derivatives excluded from this run. The 280 originals are readable and SHA-unique; pHash found no pairs at Hamming <=8, and no exact SHA overlap with the previously trained manifests checked. A small MobileNetV3-Small exploratory baseline (8 epochs) achieved 88.10% validation accuracy, 73.81% test accuracy and 73.79% test macro-F1 on a stratified image-level split (196/42/42). This is not independent by plant/site/session. EXIF/source confounding is severe: 127/151 Healthy images carry iPad Pro metadata from 2024-07-10, while 113/129 Disease images have no EXIF; 29 images across classes carry SM-G981B metadata from 2024-05-15. Folder labels were not independently expert-reviewed. Keep this model research-only and do not integrate it into diagnosis. Source: https://zenodo.org/records/17368692. Full audit and Model Card: `results/plasmopara-v2-exploratory-2026-11-25/`.

## Consolidated research-model evidence registry — 2026-11-25

A central, machine-readable inventory is maintained at `data/model-evidence-registry.json`, with the Arabic interpretation in `docs/RESEARCH_MODEL_REGISTRY_AR.md`. It preserves task boundaries: PlantVillage multi-crop, grape-specific models, citrus models, mixed fruit leaf states, and cultivar morphology are not one shared label space. Metrics are source/split-specific and must not be averaged or used as calibrated confidence. Blocked FieldVitis, ESCA Mendeley and Citrus Zenodo datasets remain excluded from diagnostic training. The application model remains disabled pending its existing independent Syrian coastal field-validation gate.

## Reference and dataset review consolidation — 27 November 2026

### Additional grape differential references

The following knowledge-base records are `reference_only`, not reports of confirmed disease on the Syrian coast and not training labels:

- **Grapevine black rot — *Phyllosticta ampelicida* (syn. *Guignardia bidwellii*):** round to polygonal tan/brown leaf lesions with darker margins; mature lesions may show black pycnidia. Keep leaf, cane and bunch symptoms as separate image tasks. Sources: [EPPO](https://gd.eppo.int/taxon/GUIGBI), [INRAE ePhytia](https://ephytia.inrae.fr/en/D/1929), [University of Minnesota Extension](https://apps.extension.umn.edu/garden/diagnose/plant/fruit/grape/leavesspots.html).
- **Esca complex:** a multifactorial grapevine trunk-disease syndrome, not a single leaf pathogen. Foliar tiger-stripe-like symptoms are insufficient for diagnosis without trunk/wood context. Source: [INRAE ePhytia](https://ephytia.inrae.fr/en/C/6969/Grapevine-Main-symptoms).
- **Grape erineum mite — *Colomerus vitis*:** upper-surface warty swellings with corresponding felt-like erineum patches underneath; keep this eriophyid mite distinct from tetranychid spider mites, thrips and fungal mildews. Source: [UC IPM](https://ipm.ucanr.edu/home-and-landscape/grape-erineum-mite/).

Two 2026 *Plasmopara viticola* studies were added as research references: an Italian population study (DOI [10.1094/PDIS-05-26-0915-RE](https://doi.org/10.1094/PDIS-05-26-0915-RE)) and Swiss airborne-sporangia monitoring (DOI [10.1128/aem.02152-25](https://doi.org/10.1128/aem.02152-25)). Neither establishes Syrian pathogen populations, prevalence, or locally validated weather thresholds.

### Additional dataset and resource candidates

These records are metadata-only until their exact archives, image-level rights, provenance, labels and duplicates are audited:

- Spain/Norway grape downy-mildew images: 281-image Zenodo candidate; its dataset Rights field has no visible license value. [Zenodo record](https://zenodo.org/records/17368692).
- Morocco field citrus: 611-image Mendeley candidate with mixed leaf/fruit images and four reported labels; separate organs and verify file-level terms and annotation claims. [Mendeley record](https://data.mendeley.com/datasets/szsms728jf/1).
- PlantVillage original release: controlled-background reference set; exact image-package license is unresolved and must not be inferred from the paper or third-party mirrors. [Repository](https://github.com/spMohanty/PlantVillage-Dataset), [TFDS catalog](https://www.tensorflow.org/datasets/catalog/plant_village).
- New Plant Diseases/Kaggle: augmented PlantVillage derivative, not independent field data; group derivatives with source images and verify terms. [Kaggle record](https://www.kaggle.com/datasets/vipoooool/new-plant-diseases-dataset).
- PlantDoc: field-like classification candidate, but internet-scraped source-photo rights and labels need image-level review despite the repository's CC BY 4.0 declaration. [Repository](https://github.com/pratikkayal/PlantDoc-Dataset).
- PlantSeg: lesion-segmentation resource, not a classification dataset; Zenodo's current Rights field has no license value. [Zenodo](https://zenodo.org/records/13762907).
- LeafNet/LeafBench: gated mixed-source vision-language/VQA resource; dataset-card license tags do not automatically clear every embedded image. [LeafNet](https://huggingface.co/datasets/enalis/LeafNet), [LeafBench](https://huggingface.co/datasets/enalis/LeafBench).

Existing FieldVitis and northern-Portugal records retain the more recent main-branch archive/license audit status; older metadata from the November 22 branches was not allowed to overwrite those stronger audits. No images were added, no training was run, and no new record was promoted to `expert_confirmed`.


## Weekly research and model audit — 2026-11-29

### New and materially updated dataset evidence

- **Fez citrus leaf-only dataset (Mendeley V1, 2026-11-23):** 610 images from Fès-Meknès, Morocco, in four visual categories: apparently healthy, greasy-spot-like, California-red-scale-like, and greening-like. The contributor reports manual annotation with assistance from a domain expert and a supplied 424/93/93 train/validation/test split. The Mendeley landing page lists CC BY 4.0. It does not provide per-class counts or demonstrate tree/site-disjoint splitting. The archive and image-level provenance were not inspected. A separate 611-image mixed leaf/fruit dataset by the same contributor from the same region has almost identical class names; possible repackage/overlap must be checked by SHA-256 and pHash before treating the two records as independent. Metadata only; no download. Source: https://data.mendeley.com/datasets/kzt9ksmtn2/1
- **North Portugal grapevine field dataset:** the 2026 Data in Brief article describes 5,267 in-situ grape-leaf photographs from four vineyard sites in northern Portugal, with 1,122 healthy leaves, 1,006 downy-mildew, 1,126 powdery-mildew, 1,000 Esca-complex, and 1,013 erineum-mite images. Healthy leaves include Loureiro, Viosinho and Malvasia Fina cultivars. The paper explicitly says disease labels are based on visible symptoms without laboratory confirmation, some leaves show mixed symptoms, disease/site/date distributions are uneven, and there are no lesion masks or severity labels. The Zenodo archive's own license and file terms remain unverified; the article's CC BY 4.0 does not automatically license the image archive. The project’s previous audit recorded the Zenodo record as unavailable (HTTP 410). No download. Sources: https://doi.org/10.1016/j.dib.2026.112743 ; https://zenodo.org/records/17343473
- **FieldVitis V2:** the archived Zenodo API response records `metadata.license.id=cc-by-4.0`; the archive MD5 was verified in the existing research audit. This resolves the record-level license uncertainty, but not the image lineage: the 555 images are compiled from ESCA-dataset, PlantDoc and Grape Disease without a per-image source mapping or biological group IDs. The existing audit found strong EXIF date/camera association with classes. Keep it blocked for diagnostic training despite the license. Source: https://zenodo.org/records/17307846
- **GVLiD V5:** the source record remains CC BY 4.0 and the 2026 paper describes 34 vineyards and expert annotation agreement. The project audit found 1,344 folder/metadata label conflicts, 446 exact-SHA duplicate groups (1,514 rows; three cross-label groups), and only 1,323 previously curated Esca/Healthy images retained for the old two-class run. The remaining 2,154 rows were excluded/quarantined; the retained subset covers 28 vineyards. Its per-image split was reconstructed from the prior training summary, not recovered as the original split. No additional GVLiD image bytes were available for visual re-review this week. Sources: https://data.mendeley.com/datasets/wkymf8bhcg/5 ; https://www.nature.com/articles/s41597-026-07431-9

### Cross-dataset evaluation, calibration and model acceptance

- The GVLiD Esca-vs-Healthy model was stress-tested on 515 images from a separate five-class grape dataset. It achieved only 0.624 AUROC when Esca probability was used as an unknown-disease score; 26.8% of images from the four unseen disease classes were predicted as Esca at the exploratory 0.5 threshold. This fails the current open-set rejection gate. The external source labels are themselves folder-derived and are not independent expert-confirmed ground truth.
- Temperature scaling on the five-class grape baseline was fitted on its validation split (T=1.439). On that source's held-out test split, ECE fell from 0.120 to 0.057 and NLL from 1.043 to 0.966, while accuracy remained 61.17%. This is a source-specific calibration result, not a transferable Dr.Plant confidence threshold.
- Temperature scaling of the GVLiD binary model improved in-domain NLL but increased false Esca alerts on unseen-disease images. It is not enabled.
- The 26 November grape continual-fine-tuning candidate improved validation Macro-F1 from 63.73% to 65.32% (+1.59 points), but its three-fold pHash-group CV mean gain was only about +0.48 points, with one fold declining. The folds are not plant/farm/site independent, no historical test images were loaded for this experiment, and the shape/texture fusion ablation remained below the teacher. The candidate is research-only and is not merged into the unified model.
- Citrus Field V3 remains a single Moroccan orchard/campaign benchmark (610 images after one conflicting row was quarantined). Its tree-held-out test Macro-F1 is 85.76%, but this is not cross-orchard or Syrian validation. A separate research-branch pHash review flagged five candidate pairs, including one cross-split and one cross-label pair; those pairs require resolution before that split can be considered leakage-cleared.

### Unused-image review and training decision

A group-level ledger was added at `research/training-results/2026-11-29/unused-image-ledger.csv`. It links to the existing row-level manifests where available and records prior use, crop/plant part, task, license, labels, duplicate state and exclusion reason. Key outcomes:

- **New images accepted for training this cycle: 0.**
- The 2,154 non-retained GVLiD rows are not present as image files in the active workspace; metadata alone is insufficient for visual review.
- The 610-image new Fez citrus record is not counted as new independent data until its archive is inspected and overlap with the 611-image mixed-organ record is resolved.
- The 5,267-image Portugal grape set remains metadata-only because the dataset archive license/access is unresolved.
- FieldVitis V2 is licensed but remains blocked by missing per-image upstream mapping, missing plant/site/session groups and EXIF/class confounding.
- Previously used Citrus Field V3 (610), Citrus Zenodo V1 (1,863 unique), GVLiD curated subset (1,323), and Grape Leaf Health (2,574 unique) are not counted as new images. Existing exact and near-duplicate exclusions remain in the ledger.
- Dryad Vitis morphology images are a separate controlled-lightbox morphology/cultivar task, not disease labels. The prior pilot used only a 127-image subset; the remainder has not been imported or inventoried as disease-training data.

### Public grower-community scan

Public Reddit discussions in r/viticulture included a May 2026 post where commenters disagreed between powdery and downy mildew, and a September 2026 post about shrivelling grape berries with speculative, conflicting explanations. These are public anecdotal leads only: they lack the expert review and complete crop/site/season evidence required for a disease record or training label. No private groups or private content were accessed, and no social-media item was promoted to `reported` or `expert_confirmed`. Sources: https://www.reddit.com/r/viticulture/comments/1tdkvr2/what_are_these_spots_on_my_grape_vine/ ; https://www.reddit.com/r/viticulture/comments/1wbhs4x/why_do_my_grapes_shrivel_up_and_dry_like_this/

### Execution limits and integration decision

No training or foundation-encoder experiment was run in this cycle. The persistent Box could not be started because its machine-time wallet was empty; no paid top-up was made. The previous environment audit also recorded no cached DINOv2/timm/transformers checkpoint and very low free disk space. No source archive or image was downloaded, no image was added to GitHub, no model weights or unified registry version were changed, and the production model manifest remains `enabled: false`. No local Bun commands were run; GitHub Actions on the updated PR are the only remote validation path. This is a research/evidence update, not a model-training or diagnostic-performance claim.

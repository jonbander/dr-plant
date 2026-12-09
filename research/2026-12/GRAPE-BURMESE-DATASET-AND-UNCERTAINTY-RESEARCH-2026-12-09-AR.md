# New grape field-data and reliability research lead — 2026-12-09

## 1. Burmese Grape Leaf Disease Dataset (new candidate)

**Source:** Rahman et al. (2025), Mendeley Data V1, DOI: [10.17632/k6gy38xv89.1](https://doi.org/10.17632/k6gy38xv89.1)  
**Landing page:** https://data.mendeley.com/datasets/k6gy38xv89/1  
**Reported license:** CC BY 4.0 (verify package-level license/attribution before redistribution).  
**Reported original images:** 3,103; Mendeley lists an original-image ZIP of approximately 7.9 GB and a separate augmented ZIP of approximately 909 MB. Do not use the augmented archive for independent evaluation.

| Class | Images |
|---|---:|
| Healthy | 1,006 |
| Anthracnose / brown spot | 447 |
| Insect damage | 990 |
| Powdery mildew | 296 |
| Yellow leaf spot | 364 |
| **Total** | **3,103** |

The source description reports two collection locations in Bangladesh:
- Toponer Lotkon Bagan, Kaligonj–Nagori Road, Nagarvala (23.88658723621705, 90.47780500780843)
- Itakhola Bus Stand, Narsingdi (23.980154076764684, 90.7332739352483)

Capture devices are reported as Realme 8 and Redmi Note 7 Pro Max. These are site-level details only: the public description does not establish a per-image site/vine/session key, plant identity, expert adjudication, or diagnostic confirmation. Therefore it is a **field-source candidate**, not yet a valid group-disjoint benchmark. "Insect damage" must not be relabelled as mites/thrips without image-level evidence; "yellow leaf spot" must not be conflated with nutrient deficiency.

### Decision
**Acquire metadata/sample first; do not immediately download or merge the 7.9 GB archive.** The next audit must:
1. inspect the ZIP directory and metadata before extraction;
2. determine whether filenames encode site, date, vine, or capture session;
3. compare the 3,103 originals with NGLD, Lemon/Grape assets, PlantDoc, HERMOS, GVLiD, Portela, and existing archives by SHA-256 and conservative pHash;
4. visually inspect class examples and a stratified sample of labels;
5. keep augmented images out of validation/test and deduplicate all derivatives against originals;
6. obtain an expert label review protocol and source-level provenance.

The two reported sites may support a site-held-out experiment only if individual images can be reliably mapped to site. If that mapping is absent, no site-disjoint claim is permitted.

## 2. Newly reviewed 2026 reliability paper

Ergün et al., *Confidence and uncertainty aware deep learning for reliable grape leaf disease diagnosis under real world field conditions*, Frontiers in Plant Science, published 16 July 2026.  
DOI: [10.3389/fpls.2026.1839652](https://doi.org/10.3389/fpls.2026.1839652)  
Full article: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1839652/full

The paper evaluates raw softmax, temperature scaling, Monte Carlo dropout (20 stochastic passes), and an MC-dropout + temperature-scaling ensemble. It reports a separately collected external dataset of 500 leaves from four vineyards (three in Trabzon, one in Rize), initially sampling 30 vines per vineyard and five leaves per vine. The external labels were binary healthy/diseased based on field visual inspection; this is not a pathogen-specific diagnostic gold standard. The article's data availability statement says further inquiries should be directed to the corresponding author, so the 500-image external set is **not confirmed as a public downloadable archive**.

The external test results are particularly relevant:
- EfficientNet-B0 ensemble: accuracy 73.8%, macro-F1 73.3%, MCC 0.468, ROC-AUC 0.804.
- MobileNetV3-Large ensemble: accuracy 71.8%, macro-F1 71.2%, MCC 0.429, ROC-AUC 0.787.
- Raw inference was substantially overconfident: ECE 0.287 / 0.312 and NLL 0.981 / 1.043 respectively.
- Temperature scaling reduced ECE to 0.038 / 0.042 in the reported external evaluation without changing the predicted class labels. The paper's Table 4 reports ensemble ECE of 0.051 / 0.057, so do not conflate temperature-scaling-only results with the combined ensemble row.

### Implications for Dr.Plant
1. **Confidence must be evaluated separately from class accuracy.** A high softmax score is not evidence of correctness under field/domain shift.
2. Temperature scaling is a post-hoc calibration step requiring a separate, representative validation set. It cannot correct wrong class assignments and must never be fitted on the external test set.
3. MC dropout is only applicable if the exported graph preserves active dropout/stochastic inference; the current deterministic ONNX specialists cannot be assumed to support it.
4. An ensemble must combine compatible outputs or use a validated decision layer. The current specialists have different label spaces; raw probabilities across them must not be averaged as if classes were aligned.
5. Dr.Plant needs explicit **abstain / uncertain / out-of-scope** outcomes, evaluated by coverage-versus-risk curves, selective accuracy, ECE, Brier score, NLL, and class-wise confusion—not an arbitrary confidence cutoff.
6. The Portela external test already revealed confident cross-disease confusion. Calibration alone will not repair that semantic failure; label ontology, specialist routing, OOD detection, and independent field validation remain necessary.

## 3. Immediate work order

- Keep Phase 0 **NO-GO** until the 150 Dryad leaf-mask preannotations have two independent human reviews and expert adjudication, and source-level provenance/splits are resolved.
- Add Burmese dataset as a reported candidate only; do not train on it yet.
- Request the 500-image Turkish external dataset and its vine/site metadata from the paper's corresponding author; do not represent it as publicly available.
- After Phase 0, run a frozen-weight reliability baseline on the existing external sets before any new training: record logits/probabilities if available, confidence, class disagreement, ECE/Brier/NLL where ground truth is trustworthy, and abstention coverage-risk. Use validation-only calibration.
- Only then decide whether to retain, recalibrate, distil, or retrain each specialist. Preserve existing weights and keep production disabled.

## Evidence links
- Burmese dataset record: https://data.mendeley.com/datasets/k6gy38xv89/1
- 2026 reliability paper: https://doi.org/10.3389/fpls.2026.1839652
- Paper's external validation description and results: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1839652/full


## 4. Italy multispectral vineyard dataset — high-value modality candidate

**Source:** Saccuti, Graziosi & Lodi Rizzini (2025), Zenodo DOI [10.5281/zenodo.14936376](https://doi.org/10.5281/zenodo.14936376).  
**Package:** 4.8 GB ZIP; Zenodo explicitly lists **CC BY 4.0**.  
**Collection:** two vineyards belonging to Cantine Riunite in Correggio, Emilia-Romagna, Italy; three Lambrusco cultivars (Ancellotta, Marani, Salamino).  
**Capture:** MicaSense RedEdge-P with six bands (blue, green, red, red-edge, NIR, panchromatic) plus calibration panels and downwelling light sensor; 172 image captures.  
**Structure:** raw data are grouped into unique SESSION folders corresponding to a specific vineyard plant; each capture contains six spectral-band images. Annotation JSON maps plant/session entries to health labels, vineyard location, acquisition period, vineyard type, and capture count.

### Why it matters
This is the strongest newly found candidate for a separate **multispectral / whole-vine expert**, not a drop-in RGB leaf classifier. It contains Esca and Flavescence dorée, and it has per-plant SESSION structure that can support grouping if the annotation JSON maps sessions consistently. It may provide color-independent spectral evidence (especially red-edge/NIR) that RGB-only models cannot observe.

### Limitations and gates
- Only 172 captures and two vineyards; plant-level observations, not thousands of independent leaves.
- Disease/healthy counts are imbalanced.
- Authors report that late acquisition allowed sunburn and nutritional symptoms to obscure disease cues.
- Multispectral alignment, radiometric calibration, band-specific preprocessing, and sensor-specific validation are mandatory.
- Must inspect the annotation JSON and SESSION-to-plant mapping before any split; all six bands from a capture and all captures from one plant must remain in the same fold.
- Do not synthetically create six-channel inputs for existing RGB specialists or mix this data with RGB datasets as if sensor domains were equivalent.
- Keep this as a separate research branch/module; no training before Phase 0 closes.

**Decision:** HIGH PRIORITY for post-Phase-0 multimodal research, subject to session/plant audit and calibration checks. It is more useful for a future Esca/Flavescence whole-vine specialist than for the first RGB leaf MVP.

## 5. Morocco grape-bunch powdery mildew severity dataset — separate organ task

**Source:** Slimani (2026), Mendeley Data V1, DOI [10.17632/z2f3vdc6nh.1](https://doi.org/10.17632/z2f3vdc6nh.1).  
**Reported package license:** CC BY 4.0.  
**Data:** 2,068 field photographs of grape bunches collected during the 2023 fruiting season at one commercial vineyard in Bouarg, Nador Province, northeastern Morocco. Sony α230, 3872×2592.  
**Labels:** ordinal visible powdery mildew severity: Healthy, Mild, Moderate, Severe (0–3), linked by image_id/global_degree with comments and exclusion indicator.

### Decision
This is **not leaf data** and must not be merged into the leaf classifier. It is a promising independent bunch/fruit severity module and could later extend Dr.Plant from leaf diagnosis to whole-vine organs. The source itself warns that it represents one vineyard and one season; it cannot establish regional generalization. Split original images before patching or augmentation, and keep every derivative with its parent image. No training until provenance, metadata, and expert label sampling are audited.

## 6. Updated source priorities

1. Finish Dryad human double-review and expert adjudication; this remains the immediate Phase 0 blocker.
2. Request the Turkish 500-image four-vineyard external validation set and its vine/site keys from the 2026 reliability paper's corresponding author.
3. Audit the Italian multispectral archive's SESSION/annotation structure and calibration pipeline before deciding whether it can support a separate plant-level split.
4. Inspect Burmese original ZIP metadata and image provenance before deciding whether the 7.9 GB archive is worth acquiring.
5. Audit the Morocco bunch dataset as a separate organ/severity task, not as leaf training data.

These are source-audit priorities, not authorization to train. Production stays disabled.


### Multispectral session structure — additional audit detail

The paper's session table resolves an important provenance point: a SESSION is intended to represent a specific grapevine plant, not merely a camera batch. The disease rows list these sessions:
- Flavescence dorée: Marani 0001, 0003, 0005, 0006, 0009, 0010, 0011, 0014, 0016; Ancellotta 0020, 0021; Salamino 0023, 0024, 0025, 0026, 0029.
- Esca: Marani 0007, 0008, 0012, 0015, 0016; Salamino 0025.
- Healthy: Marani 0002, 0004, 0013, 0017, 0018; Ancellotta 0022; Salamino 0027, 0028.
- Calibration panels: 0000 and 0019.

Two sessions (0016, 0025) are explicitly shared across FD and Esca labels. This is not necessarily an annotation error: the paper says those captures contain plants affected by both diseases. The annotation is therefore potentially multi-label at plant/session level. Do not force a single mutually exclusive label without inspecting the JSON and the actual plant-level semantics. Session 0019 contains calibration panels for two cultivars in the same field and must not be treated as a disease sample.

The collection protocol says agronomists visually identified plants; plants showing only confounding symptoms such as sunburn or nutrient deficiencies were labelled healthy. This makes the healthy class operationally "no target disease recognized in the field" rather than a laboratory-confirmed pathogen-negative control. The paper also warns that late-season sunburn/nutritional symptoms obscured FD/Esca on some plants.

**Required split rule:** group all raw and processed outputs, all six bands, every capture angle, all file formats, and every derivative by the annotation's plant SESSION. The two mixed FD+Esca sessions must remain multi-label or be quarantined for expert adjudication. Calibration-panel sessions are excluded from disease training/evaluation. A split by individual capture or band would leak the same plant across folds.

This structure materially improves the dataset's potential value, but it does not make the small two-vineyard sample sufficient for a stand-alone production expert.


## 7. French hyperspectral grape-leaf reference dataset

**Source:** INRAE data.gouv.fr, DOI [10.57745/WW7TY7](https://doi.org/10.57745/WW7TY7).  
**Dataset:** 205 grape leaves, seven varieties, reflectance spectra in visible/near-infrared range, including healthy leaves and leaves with biotic and abiotic foliar symptoms.  
**License shown by repository:** Etalab Open License 2.0 (compatible with CC BY 2.0).  
**Acquisition:** controlled hyperspectral measurement, not field RGB photographs.

### Decision
This is a small but strategically useful **spectral physiology reference**, especially for investigating disease-vs-abiotic symptom separability and nutrient-stress confounders. It is not suitable as a substitute for natural field-image validation and must not be merged into RGB classifier training as ordinary images. Keep as a reference / future spectral branch. Audit class-level sample counts, disease identities, measurement protocol, and any shared leaves before use.

Source page: https://entrepot.recherche.data.gouv.fr/dataset.xhtml?persistentId=doi%3A10.57745%2FWW7TY7


## 8. Reassessment of the French Tardif expertized dataset already held in Box

This is not a newly discovered archive: it is the existing Tardif Esca V2 source previously audited in Box. The paper and Mendeley record confirm that it is one of the most relevant sources for Dr.Plant's target because it covers **Flavescence dorée (FD), Esca, and confounding biotic/abiotic symptoms across whole vines and multiple organs**.

**Source:** Tardif et al. (2023), Mendeley Data V2, DOI [10.17632/3dr9r3w3jn.2](https://doi.org/10.17632/3dr9r3w3jn.2); article DOI [10.1016/j.dib.2023.109230](https://doi.org/10.1016/j.dib.2023.109230). Reported license: CC BY 4.0.  
**Collection:** 1,483 RGB whole-vine images, acquired in Nouvelle-Aquitaine, France, during 2020–2021, across 14 vineyard blocks and five varieties: Cabernet Sauvignon, Cabernet Franc, Merlot, Ugni Blanc, Sauvignon Blanc. Images were acquired at 1–2 m using an industrial flash.  
**Expert annotation:** field diagnosis at whole-vine scale; symptom-level labels on 744 images for FD-symptomatic leaves, Esca-symptomatic leaves, and confounding leaves; shoot and bunch annotations on 110 images; 128 segmentation masks for shoots/bunches.

### Why this source is central
- It encodes the fact that FD diagnosis is not a leaf-only task: leaves, shoots, and bunches jointly matter.
- It includes confounding diseases and abiotic/biotic stress, which is essential for avoiding false FD/Esca diagnoses.
- Expert field diagnosis and symptom-level annotations are distinct targets and must remain separate.
- The CONF versus CONF+ division is explicitly described by the authors as an arbitrary split for difficult confounders; do not treat it as a biological taxonomy or a clean disease class.

### Previously completed archive audit in Box (not yet fully mirrored to GitHub)
- 1,483 JPEG, 744 JSON annotation files, 128 PNG masks.
- 36 exact-duplicate groups and 67 non-exact pHash candidate pairs.
- A same-SHA image has conflicting M21/CONF+ and M21/FD labels.
- The audit did not find reliable per-image site/block/vine/session identifiers in the downloaded archive, despite the paper describing collection across 14 blocks and two years. Thus the paper-level acquisition design cannot automatically be converted into a valid group split from the available archive.
- The mask palette has 367 RGB colors and requires a documented palette audit before using masks as segmentation targets.

### Decision
**Very high scientific priority, but still blocked for new training.** Preserve the expert field diagnosis and symptom annotations as separate tasks; quarantine conflicting duplicate labels; inspect the 67 pHash candidates; reconstruct block/year grouping only if the original authors can provide a reliable image-to-block/vine mapping. Do not assume image-level random splits are independent. This source should anchor a future multi-organ FD/Esca/confounder specialist once provenance and split gates are satisfied.


## 9. French 3D2cut Single Guyot vine-structure dataset

**Source:** Zenodo DOI [10.34777/azf6-tm83](https://doi.org/10.34777/azf6-tm83), record https://zenodo.org/records/7679898.  
**Package:** 4.4 GB, 1,511 grapevine images, JSON annotations.  
**Coverage:** three vineyards in three French regions; a single centered vine is usually shown against a blue/white backdrop.  
**Annotations:** branch structure, nodes, and terminations. The published split reports 1,254 training and 257 independent-test images.  
**License:** CC BY-NC-SA 4.0 (non-commercial, share-alike).

### Decision
This is a **vine morphology / structure** source, not a disease dataset. It may support a future organ-structure model (trunk/canes/nodes) and help localize leaf/shoot/bunch context in whole-vine images, but its artificial backdrop limits direct field transfer. Because of CC BY-NC-SA 4.0, it is **research-only unless a compatible use case and obligations are explicitly reviewed**; do not include it in any commercial model/package or redistribute derivatives without resolving the share-alike terms. It is not required for the first grape-leaf disease model and should remain lower priority than the expertized Tardif source.


## 10. Architecture consequence: expert diagnosis must be multi-stage and multi-organ

The evidence from Tardif and the Italian multispectral collection changes the target architecture for the grape expert. A single leaf softmax classifier cannot represent all of the evidence required for diseases such as Flavescence dorée and Esca.

Proposed research architecture (not yet implemented or trained):
1. **Image quality / scope gate:** reject non-grape, unusable, too-blurry, or unsupported images before disease inference.
2. **Organ and context router:** detect whether the input contains leaf, shoot/cane, bunch, or whole vine; preserve organ identity and scale.
3. **Specialist perception modules:** leaf RGB specialist; shoot/bunch symptom detector; optional whole-vine context model; later, a separately calibrated multispectral branch.
4. **Symptom evidence layer:** describe observed symptoms (chlorosis, interveinal pattern, necrosis, deformation, powdery growth, bunch drying, shoot lignification state) without immediately equating one symptom to one pathogen.
5. **Differential diagnosis layer:** compare disease, pest, nutrient, abiotic, and normal seasonal explanations. The CONF/CONF+ labels in Tardif are useful hard-negative evidence, not disease names.
6. **Cross-organ reasoning:** combine evidence from multiple organs only when the same vine identity is known; do not combine unrelated leaf photos as if they came from one plant.
7. **Uncertainty / abstention:** output a ranked differential or "insufficient evidence / expert review required" when organs conflict, the image is OOD, or the model has not been validated for the target region.
8. **Local knowledge synchronization:** use the locally cached, versioned disease knowledge base during inference; sync verified updates only when connected.

This architecture preserves the existing specialist weights while giving the system a path from image classification toward expert-like differential reasoning. Each module must have its own dataset, labels, grouped split, calibration, and acceptance gate. The system must never turn a weak or ambiguous visual pattern into a confident pathogen diagnosis.

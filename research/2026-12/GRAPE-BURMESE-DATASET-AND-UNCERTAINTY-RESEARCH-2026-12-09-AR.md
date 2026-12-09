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

# Pending dataset training queue — 2026-11

| Dataset | Crop/task | Audit status | Training decision |
|---|---|---|---|
| ESCA-dataset V1 (Mendeley 89cnxc58kj/1) | Grapevine leaf classification, Esca/Healthy | Downloaded; 1,770 decoded; two near-duplicate healthy images quarantined | Exploratory baseline trained; not vineyard-independent |
| GVLiD V5 (Mendeley wkymf8bhcg/5) | Grapevine leaf classification | Downloaded; 1,344 folder/metadata label conflicts; extensive exact duplicate groups; see [provenance reconciliation](../gvlid-v5-provenance-reconciliation-2026-12-20.md) | Blocked pending author clarification |
| North Portugal 2026 (Zenodo 17343473) | Grapevine field leaf classification | Paper describes 5 classes and 4 vineyard sites; Zenodo API currently returns 410 (record deleted) | Blocked: no retrievable archive |
| Plasmopara viticola 2025 (Zenodo 17368692 v2) | Grapevine leaf classification | 280 originals audited; 1,600 augmented derivatives excluded; 1 missing vs claimed count; no complete site/plant IDs; Zenodo Rights field unverified, so model weights and image manifests withheld | Historical aggregate metrics retained only; no model weights/ONNX redistributed pending rights confirmation; not independent by vineyard/site |
| Niphad Grape Leaf Disease Dataset V5 | Grapevine leaf classification | Downloaded; CC BY 4.0; 2,726 images, 333 extra exact copies quarantined, 415 pHash near-duplicate pairs, 4 cross-label images quarantined; no EXIF/site IDs | Exploratory 4-class MobileNetV3-Small trained and ONNX exported; not independent by site/plant |
| FieldVitis (Zenodo 17289931) | Grapevine leaf classification | 656 reported images; explicitly compiled from ESCA-dataset, PlantDoc and Grape Disease; Zenodo Rights field is blank and latest-version link needs checking | Blocked pending license and source-overlap audit |
| Grape Leaf dataset for Health Classification (Mendeley 378c69nwk5/1) | Grapevine leaf classification | 18,000 total reported includes 3,000 raw plus 15,000 augmented; CC BY 4.0; augmentation lineage and archive audit pending | Candidate; never split augmented derivatives across folds |
| Multi-Fruit Leaf Image Dataset V1 | Guava/Jackfruit/Mango/Olive leaf-condition classification | Original-only inner archive retrieved via range requests; CC BY 4.0; 2,308 originals; 18,000 augmented excluded; 283 pHash pairs and 228 cross-label paths quarantined; incomplete site metadata | Separate 18-class leaf-condition baseline trained and ONNX exported; not a disease-only model or site-independent |
| Grapevine Bunch Images with Powdery Mildew Severity V1 | Grape bunch severity classification | CC BY 4.0; 2,068 field images; 4.21 GB download; separate bunch task; not downloaded due current Box disk headroom | Pending; retrieve selectively when storage permits |
| Multi-Crop Disease Dataset Roboflow V3 | Multi-crop object detection | 21,875 images reported; 30 classes; archive explicitly declares Roboflow license `Private` | Blocked: no training/reuse without explicit permission |
| CitrusUAT | Citrus leaf abnormality / segmentation | Zenodo 8294078; license and archive annotation audit pending | Candidate; keep segmentation separate |
| Citrus Leaf Disease Dataset | Citrus classification + COCO detection | Zenodo 11148332; archive inspected; Rights field still unverified; no model weights/ONNX redistributed | Candidate; task-specific review pending |
| Citrus Field V1 — A Field-Based Image Dataset of Healthy and Damaged Citrus Leaves (Mendeley yc88xf9jg3/1, DOI 10.17632/yc88xf9jg3.1) | Citrus leaf visual-category classification only (Apparently Healthy / Greasy spot-like / California red scale-like / Greening-like) | 467 MB archive downloaded to Box quarantine (not Git); 610 images, 14 raw Tree_IDs, CC BY 4.0. Archive audit: 22 metadata split-path mismatches; 6 Tree_IDs cross splits (3 same-class); 3 Tree_ID/quadrant conflicts; 5 unresolved pHash pairs (0 cross-split, 1 cross-label); 30 dimension outliers; 18 Greening-like images expose Samsung SM-A525M/2024 EXIF despite paper listing Redmi 9C + iPhone 13 mini. No lab confirmation (Greening-like ≠ confirmed HLB); cross-version audit found 609/610 exact SHA-256 matches with old V3 (`szsms728jf.3`), 299 split differences, 67 Tree_ID/group_id differences, and five additional pHash pair groups; treat as the same underlying image corpus, not independent; see [cross-source overlap report](../manifests/reports/citrus-field-v1-v3-overlap-2026-12-20.md), [candidate review](../citrus-field-v1-candidate-review-2026-12-20.md) and [archive audit](../manifests/reports/citrus-field-v1-archive-audit-2026-12-20.md). | **Blocked — not training-ready**; author clarification, global tree-disjoint split, pHash pair review, device/date/resolution reconciliation, and metadata reconciliation required; do not use V1/V3 as independent validation sources; no signed profile/split possible while trusted Ed25519 public key is absent |
| Olive Denizli | Olive leaf classification | GitHub archive and reuse permission audit pending | Not trained |
| Morocco Olive Diseases | Olive leaf classification | Dataset access/license unresolved | Not trained |
| Turkey PlantDiseaseNet | Multi-crop field classification | License, archive, class definitions pending | Not trained |
| OPTIMA | Multi-crop object detection | Detection annotations; version/license audit pending | Keep out of image classifier |
| LDD | Grapevine object detection/instance segmentation | Annotation/provenance audit pending | Keep separate task |
| Verticillium Olive UAV | Orchard-level remote sensing | UAV/field-level, not leaf classification | Separate model/task |
| CampanetaOrangeFruit | Orange fruit detection | Fruit/multispectral task | Separate model/task |
| DiaMOS | Pear leaf/fruit symptoms | Symptom labels need clinical interpretation | Auxiliary only, not named-disease classifier |

**Warning on Citrus Field V1 metrics:** The publisher-reported ResNet18 result of **94.62% accuracy / 94.24% macro-F1** for Mendeley `yc88xf9jg3.1` is **not a Dr Plant result**; it has not been independently reproduced and is **not comparable** to the prior Citrus Field V3 run (86.57% / 85.76%). V1 and V3 are different Mendeley records but share 609/610 exact SHA-256 images; they are two releases of essentially the same image corpus, not independent datasets. Their split assignments differ for 299 shared images and their group identifiers differ for 67. V3's split-integrity audit also failed (5 pHash near-duplicate pairs, 1 cross-split, 1 cross-label; 13 alternate-partition group-leakage conflicts). Do not use either number as a head-to-head benchmark.

## Prior completed models to include in the later consolidated retraining

- Citrus Field V3 — 610 images, tree-disjoint split; test accuracy 86.57%, macro-F1 85.76%.
- Lemon V3 — 17,586 images, 18 classes; image-level split; test accuracy 71.27%, macro-F1 66.34%.
- PlantVillage V1 — 2,660 images, 38 classes; test accuracy 79.08%, macro-F1 78.30%.
- PlantVillage V2 — 54,304 images, 38 classes; test accuracy 89.36%, macro-F1 86.68%.

These metrics are source-specific and not directly comparable due to different datasets/splits. Do not pool them as one benchmark. Final consolidated training must use harmonized labels, provenance-aware deduplication, and source/plant/site-separated test sets where metadata permits.


## Weather early-warning status — 2026-11-21

- Grapevine downy mildew: conservative weather-rule screening remains in place; humid-night signal now uses >=4 consecutive night hours at RH >=95% and temperature >12°C. It is not a locally trained probability model.
- Olive peacock spot: added a browser weather panel that reproduces the published Roubal et al. (2013) two-input neural network weights (rain-event mean temperature + hours RH >85%). Source study: 325 classified rain events from one French orchard/cultivar; not calibrated for Syrian orchards.
- Both crops now show crop-specific scouting and preventive canopy/water-management suggestions; no automatic pesticide instruction.
- A local weather-event observation CSV template is provided at `research/2026-11/weather-event-observations-template.csv`. Genuine local retraining is blocked until multiple site/season groups have hourly weather and dated expert-confirmed infection/non-infection outcomes.

# Dr Plant — dataset training queue snapshot (23 November 2026)

| Dataset | Current state | Decision |
|---|---|---|
| GVLiD V5 (Mendeley wkymf8bhcg/5) | Original RAR verified: 3,477 images/metadata; 2,409 unique SHA-256; 446 exact-duplicate groups (1,068 extra copies); 1,344 folder-vs-metadata conflicts; 183 pHash pairs (182 cross-metadata-label); 28 vineyard IDs, one capture date/device; Black Rot 100 unique hashes all duplicated | Prior 1,323-image Esca/Healthy model remains historical baseline only; NO-GO new training and vineyard-disjoint evaluation pending author reconciliation. 200-row expert subset supports metadata labels over folder names (198/198 unanimous labels match metadata; 66 differ from folder). See original archive audit. |
| Citrus Leaf Disease (Zenodo 11148332 v1) | 1,863 unique images trained; 81 exact duplicate copies excluded; 16 perceptual pairs grouped | Three-class exploratory baseline; source labels unverified by Dr Plant |
| Grape Leaf Health Classification (Mendeley 378c69nwk5/1) | 3,001 raw entries audited; 427 exact duplicate copies removed; 2,574 unique raw images trained; 34 pHash pairs grouped; augmented derivatives excluded | Five-class exploratory baseline; 61.17% test accuracy / 55.08% macro-F1; weak result, not deployable |
| Portela North Portugal V1 (Zenodo 17343474) | Resized 770 MB archive recovered and MD5 verified; 5,267 images, 5,257 unique SHA; 10 exact duplicate groups; 11 pHash pairs; no exact/pHash overlap with current local grape sources | High-priority field candidate, but NO-GO training/evaluation until per-image vineyard IDs, expert review and duplicate adjudication. See Portela audit. |
| FieldVitis V2 (Zenodo 17307846) | 555 images audited; 272 exact overlaps ESCA V1, 175 GVLiD, 20 PlantDoc; 158 Leaf_blight images map to Healthy/Esca in original GVLiD metadata; only 88 unmatched with no per-image lineage | Rejected as independent source; no training/evaluation until provenance and labels resolved. See cross-source audit. |
| Grapevine bunch powdery mildew severity | 2,068 field bunch images; 4.21 GB download | Separate bunch-severity task; not a leaf classifier |
| CitrusUAT | Segmentation annotations and license need audit | Keep segmentation separate |
| Citrus orange-fruit COCO archive | Object-detection task | Keep separate from leaf classifier |
| Olive Denizli / Morocco Olive / Turkey PlantDiseaseNet | Access, labels, rights and provenance need review | Pending |
| Multi-Crop Roboflow V3 | Explicitly Private license | Do not train/reuse without permission |
| OPTIMA / LDD / CampanetaOrangeFruit / Verticillium Olive UAV | Detection, segmentation, fruit or remote-sensing tasks | Separate task pipelines |

## Training policy

- Keep classification, object detection, segmentation, bunch severity and UAV tasks separate.
- Verify archive integrity, source rights, class definitions, duplicate groups and provenance before training.
- Prefer farm/site/plant/season-disjoint splits. If unavailable, explicitly label the result as exploratory and do not claim field generalization.
- Never include augmented derivatives in a test fold when their source image is in train.
- Keep original datasets, checkpoints and prior baselines; remove only verified temporary files or regenerable caches.
- All models remain research artifacts until independent expert review and Syrian coastal field validation.
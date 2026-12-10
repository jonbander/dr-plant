# 25 — Four-crop knowledge closure audit and differential reasoning check (2026-12-11)

**Scope:** cross-file review after dossiers 20–24. Knowledge synthesis, consistency audit and synthetic reasoning check only. No model, code, runtime, labels, training or weights changed.

## 1. Canonical ownership map

| Crop/topic | Canonical owner | Supporting / historical files | Current boundary |
|---|---|---|---|
| Grapevine broad foliar differential, Esca vs trunk diseases, downy mildew | 08 broad differential; 05/12 Esca; 14 downy mildew | 05, 08, 12, 14 | Leaf-only photos cannot confirm wood pathogen or Esca causal species |
| Grapevine powdery mildew, ontogenic resistance and field-image caveats | 20 and 22 | 08, 16, 18 | L3 provisional; field phenology/cultivar and blind-case validation remain |
| Grapevine erineum mite and thrips | 20 | 08, 18 | Species-level diagnosis requires specimens/microscopy |
| Grapevine nutrient mimics | 18 initial notes; 22 evidence boundary | 08, 18, 22 | Local leaf-analysis thresholds and regional field cases absent |
| Citrus canker, scab, melanose and first-pass leaf miner/nutrition | 17 | 16, 17 | Canker suspicion requires official lab confirmation |
| Citrus mites, thrips, leaf miner and greasy-spot-like uncertainty | 21 | 17, 18 | Some evidence abstract-only; Mediterranean greasy-spot-like cause unresolved |
| Citrus canker official diagnostic boundary and nutrient mimics | 22 | 17, 21 | Region-specific status and nutrient thresholds remain unverified |
| Walnut general disorders | 10 | 10, 12, 14 | Use latest tissue-specific evidence in 23 |
| Walnut O. leptostyla, Xaj, N. quercina and Colletotrichum tissue scope | 23 | 10, 14, 18 | L3 provisional; geographic transfer/local cases remain |
| Olive peacock spot vs cercosporiosis | 24 | 05, 09, 16 | P. cladosporioides field evidence includes morphology/association but incomplete causal confirmation in recent Palestinian survey |
| Olive Xylella scorch and abiotic mimics | 24 integrated; 13 extended decline differential | 09, 13 | Xylella needs official molecular testing; scorch alone is not diagnostic |
| Source provenance and mastery status | 04 and 07 | All dossiers | Update both when evidence changes a claim/confidence |
| Historical audits | 15 and 19 snapshots; 25 current audit | 15, 19, 25 | Historical snapshots are not current topic owners |

## 2. Cross-file consistency findings

### Controlled duplication
- Esca remains in 05, 08 and 12; use 12 for advanced causal/wood evidence and 08 for broad grape differential.
- Olive peacock spot/decline appears in 05, 09 and 13; 24 is current leaf-spot differential.
- Walnut anthracnose appears in 10 and 14; 23 is latest leaf-specific differential.
- Citrus canker/scab/greasy spot appears in 17, 21 and 22; the split is intentional.
- Grape powdery mildew appears in 08, 16, 18, 20 and 22; latest details belong in 20/22.

### Corrections and clarifications preserved
1. Grapevine E. necator genotype-to-overwintering shortcut is rejected by the Hungarian seasonal study; do not revive it.
2. Portugal grape image dataset contains 5,267 in-situ field images, but labels rely on visible symptoms without laboratory confirmation. Reference-only, not gold labels or independent diagnostic validation.
3. Mediterranean greasy-spot-like symptoms should not automatically be assigned to Z. citri-griseum.
4. French 2018 walnut Colletotrichum pathogenicity assay used wounded Lara fruits. Its discussion cites a separate Chinese C. fioriniae leaf-spot experiment; do not attribute that leaf experiment to the French assay.
5. Mediterranean WalBlight model validation used artificially inoculated potted Chandler plants exposed to field conditions; it is not a natural commercial-orchard prevalence survey.
6. O. leptostyla is pathogenic for tested walnut isolates, but other fungi also caused walnut leaf necrosis in the same Sichuan study.
7. The 2026 Palestinian olive cercosporiosis survey reported morphology consistent with P. cladosporioides but no molecular confirmation.
8. Xylella-associated olive decline is a distinct vascular syndrome; scorch alone does not confirm Xylella.

### Historical wording
Older files may say a topic needs deeper full-text review or that exact visual rules remain open. Those statements were accurate when written. Dossiers 20–24 supersede those specific reading gaps, but do not remove the need for field validation. The updates below add canonical links without deleting the historical record.

## 3. Evidence and confidence discipline

Keep these evidence levels distinct:
- detected — nucleic acid or organism detected;
- isolated — recovered in culture;
- associated — repeatedly linked with a syndrome/tissue;
- pathogenic in test — symptoms reproduced under stated inoculation conditions;
- reproduced and reisolated — stronger causal evidence for the tested host/isolate/conditions;
- field-confirmed — independent expert-confirmed field cases with suitable lab support where needed.

Do not promote a claim across these levels without new evidence. A high-performing image dataset, abstract, fungal isolate or qPCR signal does not automatically prove causal identity in an individual leaf.

## 4. Synthetic differential reasoning check

These are authored knowledge-check scenarios, not real field cases and not independent blind validation.

| Case | Observation | Best-supported reasoning | Required caution |
|---|---|---|---|
| G1 — grape | White superficial powdery colonies on both leaf surfaces; no corresponding oil-spot pattern | E. necator leading differential | Confirm microscopy if needed; leaf age changes susceptibility; do not infer genotype |
| G2 — grape | Silver linear scars, black specks and distorted tender leaves | Possible thrips feeding | Mites, abrasion and spray injury remain; collect specimens for species ID |
| C1 — lemon | Continuous serpentine mine with frass on tender expanding leaf | P. citrella strong field clue | Do not infer secondary infection or species from poor image alone |
| C2 — lemon | Raised corky lesions with water-soaked/oily onset and possible halo | Citrus canker suspect; scab is key differential | Official lab confirmation required; no image-only canker declaration |
| W1 — walnut | Young leaves with water-soaked spots and chlorotic halos after wet spring | Xaj leading differential | Fungal necrosis overlaps; sample and test; pathovar not visible |
| W2 — walnut | Irregular brown blotches with later dark subepidermal fungal structures | O. leptostyla and other leaf fungi remain | Microscopy/multilocus testing; other fungi can produce necrosis |
| O1 — olive | Upper surface circular concentric olive/grey/dark rings | V. oleaginea leading differential | Latency and weather history matter; local model validation required |
| O2 — olive | Irregular upper chlorosis/necrosis and corresponding grey-sooty lower sporulation | P. cladosporioides suspected | Microscopy; molecular confirmation where required |
| O3 — olive | Leaf-tip scorch plus progressive twig/branch desiccation and upper-crown decline | Xylella-associated OQDS serious differential | Scorch alone is not diagnostic; official qPCR/plant-health testing |
| X1 — any crop | Broad yellowing/leaf drop during heat/drought, without consistent discrete lesions | Abiotic stress/senescence plausible | Biotic and abiotic stress can coexist; use soil, irrigation and lab evidence |

**Outcome:** the reference base contains key discriminators and uncertainty for these ten constructed cases. It avoids unsupported species-level certainty. This is a synthetic reasoning check only, not L4 case-tested mastery, because the cases were generated from the same knowledge base rather than an independent expert-labelled field set.

## 5. Four-crop readiness decision

| Crop | Reference coverage | Current status | Blocking evidence |
|---|---|---|---|
| Grapevine | Broad disease, trunk disease, powdery/downy, mites, thrips, nutrient and field-image caveats | Reference foundation adequate; L2–L3 by topic | Independent expert-labelled field cases; specimen-confirmed mites/thrips; blind set |
| Lemon/citrus | Canker, scab, melanose, leaf miner, mites, thrips, greasy-spot-like syndrome and nutrient mimics | Reference foundation adequate; L2–L3 by topic | Current local pest distribution; lab-confirmed regional cases; full-text seasonal Mediterranean leaf-miner study |
| Walnut | Xaj, O. leptostyla, N. quercina, Colletotrichum tissue scope, abiotic senescence | Reference foundation adequate; L2–L3 by topic | European/Syrian cultivar-specific leaf cases; local expert-confirmed pathogen testing |
| Olive | Venturia, Pseudocercospora, Xylella scorch, mixed communities and abiotic mimics | Reference foundation adequate; L2–L3 by topic | Molecular/pathogenicity confirmation for some Pseudocercospora cases; local Xylella/abiotic differential cases |

**Decision:** literature/reference coverage for the four existing crops is complete enough to stop expanding disease lists and move to knowledge consolidation and independent case-set preparation. This does not mean the model is ready, expert or field-validated. Do not add new crop species yet.

## 6. Next sequence

1. Keep this branch as the single research source of truth.
2. Build an independent expert-labelled case set from real grape, lemon, walnut and olive field images, with leaf age, cultivar, season, orchard context and lab status where relevant.
3. Run blind differential evaluation only after that set exists; report abstentions and uncertainty, not just accuracy.
4. Only after separate explicit authorization may knowledge injection, training or model/runtime changes be considered.

## 7. Audit metadata

- Dossiers reviewed: 05, 08–10, 12–18, 20–24.
- Current detailed owners: 20–24 plus topic-specific historical owners listed above.
- Source register: 04.
- Current mastery ledger: 07.
- Historical audits: 15 and 19.
- Current audit: 25.

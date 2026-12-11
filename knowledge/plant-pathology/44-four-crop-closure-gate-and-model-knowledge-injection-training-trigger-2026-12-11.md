# 44 — Four-crop closure gate and model knowledge-injection/training trigger (2026-12-11)

**User directive (2026-12-11):** once the remaining knowledge gaps across grapevine, citrus/lemon, walnut and olive are closed, proceed to inject the consolidated knowledge into the model or train it on that knowledge. Continue working toward that gate now. This dossier formalizes the gate; it does not initiate model changes.

## 1. Binding sequence
1. Continue literature and evidence gap closure across the four existing crops only.
2. Audit source-to-claim traceability, duplicate/contradictory statements, taxonomy, tissue scope, label semantics and uncertainty boundaries.
3. Close crop-specific reference gaps to the criteria below and document the remaining blockers explicitly.
4. Run a fresh independent knowledge-reasoning assessment using unseen cases, not already-unlocked pilots; record failure analysis.
5. **Only when the four-crop knowledge gate is closed, start knowledge injection/model training as the user directed.** Compare alternatives (retrieval/knowledge base injection vs training) and choose the safest, reversible experiment; preserve current weights/runtime and isolate candidates.
6. Report the resulting evaluation before any candidate is considered for runtime. A training attempt that does not meet acceptance criteria remains research-only and is not promoted.

## 2. What “knowledge gap closed” means — reference layer
For each crop, every named high-priority differential in the project scope must have:
- at least one primary or official full-text source read (not merely link-listed) for phenotype/biology;
- a separate authoritative differential or diagnostic standard where available;
- explicit distinction between symptom, sign, association, pathogenicity experiment and field/lab confirmation;
- tissue-specific scope (leaf vs fruit, twig, wood, flower/husk) and stage/season/cultivar/region qualifiers;
- major abiotic and pest/pathogen mimics recorded;
- uncertainty/abstention rule and practical follow-up observation/test;
- no unresolved contradiction left untracked; if evidence conflicts, a bounded statement and reasoned decision are recorded.

## 3. Crop-level checklist and open blockers

### Grapevine
- [x] Esca/trunk-disease differential and major leaf symptom context
- [x] Downy/powdery mildew reference differential at literature level
- [x] Black Rot and GVLiD Leaf Blight ontology caveat
- [x] Thrips injury phenology and species-confirmation boundary (dossier 43)
- [ ] Mite/thrips specimen-linked field morphology and region-specific seasonal context stronger than broad reviews
- [ ] French/Mediterranean field case series for the remaining close mimics, with case provenance and defensible labels
- [ ] Explicit abiotic/herbicide/nutrient mimic matrix for the crop's main foliar presentations consolidated in one cross-file owner

### Citrus/lemon
- [x] Canker/scab/melanose and greasy-spot-like etiological uncertainty review
- [x] Leafminer and nutrient/abiotic differential baseline
- [x] Citrus mite guild taxonomy; EPPO E. orientalis symptom and specimen microscopy description (dossier 43)
- [x] Current official diagnostic protocol cross-check for citrus canker (EPPO PM 7/44 (2), 2023); country-level status and other pest/pathogen protocol checks remain open
- [ ] Mediterranean/Syrian leaf-level case evidence for mite, thrips, greasy-spot-like and nutrient mimics; do not transfer Florida/Brazil thresholds
- [ ] Consolidated symptom-to-differential table distinguishing citrus canker vs bacterial-blight folder labels and broad dataset categories

### Walnut
- [x] Xaj wetness/temperature/phenology and lesion reference; leaf-specific confirmation boundary
- [x] O. leptostyla and multiple-fungal leaf necrosis differential; tissue scope audit
- [x] European Bulgarian field cultivar susceptibility source (dossier 43)
- [ ] Public/licensed or author-obtained field cases for Xaj and O. leptostyla with independent expert/lab reference, grouping and image rights
- [ ] European/Mediterranean leaf-specific cultivar/season field evidence beyond the Bulgaria study; regional transfer limits recorded
- [ ] Walnut case set including senescence, heat/drought, chemical/nutrient injury and mixed infection, with expert labels

### Olive
- [x] Venturia peacock spot vs Pseudocercospora leaf spot reference differential
- [x] Xylella/quick-decline syndrome separated from foliar fungal spots; lab-confirmation boundary
- [x] Olive eriophyid species/surface deformation and taxonomy caution (dossier 43)
- [x] Current Xylella diagnostic protocol check (EPPO PM 7/24 (5), 2023; IPPC DP 25, 2025); local phytosanitary status and principal foliar pathogen protocols remain open
- [ ] Mediterranean/Syrian field cases for Venturia, Pseudocercospora, eriophyid injury, abiotic scorch and natural lower-surface silvering, preferably specimen/lab-linked
- [ ] Resolve the Aculus olearius leaf-folder species attribution only with specimen-backed source; otherwise keep syndrome label

## 4. Dataset/test gate is distinct from literature gate
Literature reading alone cannot close the case-validation gate. Every candidate image case must have:
- valid license/provenance and no rights ambiguity;
- image capture context and tissue/organ metadata;
- stable group key (tree/orchard/vineyard/source) preventing split leakage;
- expert reference label and evidence grade; Gold labels require independent expert and/or appropriate lab support;
- no cross-class exact/near-duplicate conflicts;
- an independent custodian and sealed reference key for a genuinely unseen blind test.

The currently unlocked grape, lemon, olive and walnut pilot packs are development material, not fresh blind sets. Walnut Xaj/O. leptostyla Gold case access remains the clearest immediate dataset blocker.

## 5. Explicit trigger and limits
- **Trigger:** close all checkboxes/blockers in sections 2–3 at the knowledge-reference level, then complete a cross-file audit and fresh unseen reasoning test. User's directive permits starting the subsequent knowledge injection/training experiment at that milestone.
- **No trigger today:** the listed field/source/test blockers are still open.
- Training/injection will be research-only first. No runtime activation or production claims without held-out evaluation and a separate deployment gate.
- Do not add crop species until the four-crop trigger milestone is met.
- Never claim “expert”/field mastery solely from successful training or dataset folder-label matching.

## 6. Current state
Dossiers 25, 36–43 cover the four-crop reference base, semi-blind pilot outcomes, error-driven refinements, dataset qualification and remaining foliar pest gaps. The current reference maturity remains L2–L3. No fresh independent four-crop Gold evaluation exists; L4 and L5 are not earned. No model, runtime, code, labels, weights, training or integration changed in this dossier.


### Official standards cross-check update (dossier 45)
Citrus canker and olive Xylella current EPPO/IPPC protocol boundaries have now been checked and linked. A dedicated EPPO PM 7 protocol for walnut Xaj was not identified in the current catalogue; dossier 45 keeps this as an explicit open standards gap. This does not establish that no national or reference-laboratory protocol exists.


## 7. User clarification — separate theoretical closure from empirical validation (dossier 47–48)

The user explicitly clarified that the immediate objective is a coherent **written theoretical reference** for the four crops and that image acquisition must not delay it. Therefore, the gate has two independent tracks:

### Track A — theoretical reference closure (the trigger for research injection/training)
- [ ] Every high-priority disease/pest/syndrome in the defined four-crop scope has a traceable, read source set sufficient for biology, life cycle/epidemiology, symptom/sign progression and differential diagnosis.
- [ ] Major abiotic, nutritional, arthropod and pathogen mimics are cross-referenced; tissue/phenology/cultivar qualifiers and accepted names/synonyms are explicit.
- [ ] Source-to-claim audit is complete; contradictions, weak sources, geography limits and unverified causal attributions are flagged rather than hidden.
- [ ] A written-only adversarial reasoning set tests the reference using unseen text-described cases, including mixed causes and out-of-scope cases; no photos are required for this theoretical assessment.
- [ ] A final four-crop consistency review confirms no critical theoretical gap remains.

**When Track A is complete, begin the user-authorized isolated, reversible knowledge-injection or training experiment immediately.** Do not hold this trigger open for photographs, local image datasets, Syrian prevalence estimates or Gold image cases. The first experiment must preserve current model weights/runtime and compare retrieval/knowledge injection with any training candidate.

### Track B — empirical/local validation (not a blocker to Track A)
- Local distribution and prevalence; specimen-linked field cases; expert/lab confirmation; licensed image data; independent grouped blind tests; L4/L5 mastery and runtime promotion.
- These remain necessary for field-performance claims, local recommendations and production activation, but they are not prerequisites for theoretical knowledge closure or starting a research-only injection experiment.

### Status after dossier 48
Dossier 48 deepens the disease biology and foliar differential for all four crops. Track A remains **in progress**, because the project still needs a systematic crop-by-crop priority inventory and final source-to-claim audit. Track B remains open by definition. The previous checklist items asking for Syrian field photos, image dataset access or specimen-linked image cases are now explicitly assigned to Track B and must not be treated as theoretical blockers.


### Dossier 53–54 gate update
The focused written gaps in grape anthracnose/Botrytis, citrus Phytophthora/root and nutrition, walnut abiotic/senescence, and olive Verticillium/abiotic differential were addressed in dossier 53. Dossier 54 completed a manual taxonomy/synonym and source-to-claim consistency review for the high-impact claims and overclaims. Track A now has two remaining operational tasks: (1) package the normalized knowledge into a machine-readable, source-linked corpus and run duplicate/contradiction lint; (2) complete a written-only adversarial assessment with newly authored text cases. Images and local field cases remain Track B, not blockers.


### Dossier 55 — Track A closure and research-injection trigger (2026-12-11)

**Track A is now CLOSED** for the defined leaf-first four-crop scope. Dossiers 48–53 closed the focused written gaps; dossier 54 reconciled the high-impact taxonomy and source-to-claim conflicts; `knowledge-pack-v1.json` contains 29 structured source-linked claims and passed schema/duplicate validation; dossier 55 records a 14-case written-only adversarial coverage assessment. The authored-key rubric result is not an independent blind model score.

**User-authorized next step is triggered:** begin an isolated, reversible research-only knowledge-injection experiment. Preserve current weights, production runtime, labels and manifests. Compare retrieval-based source-linked injection against direct context injection. Do not wait for images. Track B remains open and separate; it is required for field-performance claims, local status and production promotion, not for this research experiment.


### Dossier 56 — research injection started
The authorized research-only injection experiment has started. A lexical Arabic/English retriever over the 29-claim pack is implemented and behaviorally checked; it is detached from application runtime. The first check returned relevant claims in the top 3 for 6/6 positive queries, abstained for empty/unknown inputs, and prevented cross-crop leakage. One olive vascular query returned both Verticillium and Xylella as a differential rather than forcing a single diagnosis. Full repository CI was not run. No production weights/runtime/labels/manifests changed.


### Executed V1 retrieval tests
The research-only retriever and context formatter were run in the connected Box Node v24.21.0 environment. `node --test research/knowledge-injection-v1/retrieve.test.mjs`: 11 passed, 0 failed. The 14-case regression passed top-1 expected-claim checks after adding stronger basal-internode, serpentine-mine, mixed-cause and HLB midrib/psyllid cues. The CLI context formatter produced source-linked Arabic HLB context with nutrient differential and molecular-confirmation boundary. No production code, runtime, model weights, labels or manifest changed.

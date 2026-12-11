# Dr.Plant reasoning controller V1 — research only

**Status:** isolated research prototype. It is not connected to the app, production runtime, model weights, or knowledge-pack schema.

## Why this phase exists

The 2026-12-11 paired injection evaluation showed that retrieved reference claims can improve structured answers, while also creating retrieval anchoring and fabricated laboratory confirmation. The existing automatic scorer is lexical and cannot establish semantic diagnostic quality. The next change is therefore to evidence handling, not more knowledge volume or model-weight training.

## Design contract

1. **Observation ledger:** every case fact is an explicitly observed positive or negative item, typed as symptom, sign, context, test, or negative finding.
2. **Retrieval is not evidence:** a claim's presence, rank, source confidence, or wording never adds diagnostic score by itself.
3. **Crop gate:** claims for another crop are excluded; only explicitly cross-crop rules can span crops.
4. **Evidence ledger:** each candidate exposes supporting observations, missing required signs, explicitly absent signs, and contradictions.
5. **Differential, not declaration:** a candidate is eligible only after its minimum case-linked support gate. A differential is not a confirmed diagnosis.
6. **Confirmation gate:** a visually supported candidate may be returned as *suspected only*; it cannot be called confirmed until the required specimen, laboratory or official positive test is explicitly present in the case record.
7. **Fail closed:** malformed evidence, absent discriminating signs, or no supported claim leads to abstention / a request for the most useful next observation.
8. **Decision revision:** new observations are evaluated from scratch; changes in top differential and transitions to/from abstention are recorded.
9. **Provenance:** every feature and candidate retains dossier references and evidence class.
10. **No silent production changes:** do not wire this package to React, ONNX, model routing, runtime manifests, or model weights until independent evaluation gates pass.

## Current implementation

- `reasoning-controller.mjs`: deterministic evidence accounting, decision-update comparison, and unsupported-confirmation audit.
- `reasoning-contract.schema.json`: case and claim data contract.
- `four-crop-evidence-map-v1.json`: **76 normalized observations/features**, **all 28 crop-specific claims** from the 29-record knowledge pack, and three global abstention/mixed-cause rules. Each feature and claim retains source dossier pointers. It deliberately excludes the cross-crop abstention record from disease ranking and represents it as explicit rules instead.
- `validate-evidence-map.mjs`: checks claim coverage, unique IDs, crop/kind validity, support gates, feature references, required limits, and that dossier pointers resolve to actual files.
- `reasoning-controller.test.mjs`: adversarial controller unit tests.
- `reasoning-map.test.mjs`: mapping integrity and crop-specific adversarial tests.

Run from repository root:

```bash
node research/reasoning-controller-v1-2026-12-11/validate-evidence-map.mjs
node --test research/reasoning-controller-v1-2026-12-11/*.test.mjs
```

## Mapping status and limits

This is a **research-curated first mapping, not a plant-pathologist-approved diagnostic ontology**. The feature IDs normalize findings already described in the existing dossiers; they do not create new biological claims. The mapping is intentionally conservative: most candidates require two observed features, while a few compound/highly distinctive patterns have a one-feature gate. Some mapped features are syndrome-level only. Weakly supported olive anthracnose and citrus Alternaria remain explicitly excluded from ranking until stronger crop-specific, leaf-level discriminators are available.

Key unresolved boundaries retained in the map:

- Grapevine Esca/GLSD foliar expression does not identify the wood pathogen; powdery/downy mildew, mites and thrips retain surface/specimen distinctions.
- Citrus canker and HLB may be surfaced as suspected differentials but require official/validated testing before confirmation; leafminer requires an actual mine; nutrient identity is not inferred from color; Mediterranean greasy-spot-like syndrome does not automatically become *Zasmidium citri-griseum*.
- Walnut Xaj may be surfaced as suspected but remains laboratory-gated for confirmation; necrosis alone cannot distinguish *Ophiognomonia* from other fungi; abiotic drought/frost/senescence remain alternatives.
- Olive peacock spot and cercosporiosis use different surface/lesion patterns; natural silvery lower-surface trichomes are not mite evidence; Xylella and Verticillium may be suspected from broader vascular patterns but remain laboratory/official confirmation boundaries.
- Open-set and mixed-cause decisions are represented as global rules, not as disease candidates. Unsupported or ambiguous mapped topics can be retained as reference-only and excluded from ranking.

The deterministic controller currently accepts normalized observation IDs. It does not yet parse free-form Arabic/English descriptions, inspect images, infer whether a sign is actually present, or choose the next question automatically. Those require a separately evaluated model adapter and expert-reviewed case set.

## Evaluation gate before model integration

- Freeze the 40-case run and scorer as historical artifacts; do not overwrite them.
- Create a new held-out set whose answer key is hidden from the model and retrieval prompt.
- Add paired cases where one new sign should change the ranking, and counterfactual cases where a sign is explicitly absent.
- Have a plant pathologist review the mapping, case rubric and outputs blind to baseline/injected condition.
- Score unsupported certainty, fabricated tests, wrong-crop leakage, failure to abstain, and harmful false positives separately; do not collapse these into one lexical score.
- Compare retrieval-only prompt, prompt plus controller, and baseline with identical model/settings.
- Report latency and abstention coverage alongside correctness. Do not use a high aggregate score to hide any critical fabricated-confirmation error.

## Exit criteria

No production integration until held-out and independently reviewed evaluation demonstrates that the system:
- does not turn retrieved claims into findings;
- never invents tests or official confirmation;
- revises rankings appropriately when discriminating evidence changes;
- abstains on underspecified and open-set cases;
- preserves source provenance and crop boundaries.
## Adversarial step 2 — revision, contradictions, and next observation

- `adversarial-reasoning.test.mjs` adds paired vague→discriminating cases, explicit counter-evidence, wrong-crop inputs, negative-vs-positive lab-test semantics, fabricated-confirmation checks, and coexistence of independent causes.
- `next-observation-selector.mjs` selects one currently unobserved crop-linked feature, prioritizing specificity and separation of the leading candidates. It does not infer the feature from an image or free text; it only chooses what a human/model adapter should ask/check next. Laboratory tests are not suggested as the first field observation by default.
- **Bug found and fixed:** a claim with enough positive support could still pass despite an explicitly observed contradiction. The controller now blocks differential eligibility when a mapped contradiction or explicitly absent required sign is present; the contradiction remains visible in the audit output.
- The selector and controller remain research-only. Their deterministic tests validate software behavior, not biological diagnostic accuracy.

Additional commands:

```bash
node --test research/reasoning-controller-v1-2026-12-11/adversarial-reasoning.test.mjs
```

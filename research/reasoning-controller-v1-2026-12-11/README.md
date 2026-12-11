# Dr.Plant reasoning controller V1 — research only

**Status:** prototype specification and deterministic unit-tested controller. Not connected to the app, production runtime, model weights, or knowledge-pack schema.

## Why this phase exists

The 2026-12-11 paired injection evaluation showed that retrieved reference claims improve structured answers, but the model can anchor on a retrieved disease and invent a laboratory confirmation. Its automatic scorer was lexical and cannot establish semantic diagnostic quality. The next change must therefore be in how evidence is handled, not in the quantity of knowledge or the model weights.

## Design contract

1. **Observation ledger:** every case fact is represented as an explicitly observed positive or negative item, typed as symptom, sign, context, test, or negative finding.
2. **Retrieval is not evidence:** a claim's presence, rank, source confidence, or wording never adds diagnostic score by itself.
3. **Crop gate:** claims for another crop are excluded. Cross-crop claims must be explicitly marked.
4. **Evidence ledger:** each candidate exposes supporting observations, missing required signs, explicitly absent signs, and contradictions.
5. **Differential, not declaration:** the controller may return a ranked differential only when case-linked evidence reaches the gate. A candidate is not a confirmed diagnosis.
6. **Confirmation gate:** claims requiring laboratory or official confirmation remain blocked unless the corresponding test is explicitly present in the case record.
7. **Fail closed:** malformed evidence, absent discriminating signs, or no supported claim leads to abstention / a request for the most useful next observation.
8. **Decision revision:** new observations are evaluated from scratch and the change in top differential or transition to abstention is recorded.
9. **Provenance:** the future adapter must retain claim IDs, source dossier references, and evidence class in every displayed rationale.
10. **No silent production changes:** this package is research-only. Do not wire it to React, ONNX, model routing, or production manifests until an independent evaluation gate passes.

## Current implementation

- `reasoning-controller.mjs`: pure deterministic evidence-accounting functions.
- `reasoning-controller.test.mjs`: adversarial tests for retrieval-only anchoring, absent signs, differential reversal, crop isolation, confirmation requirements, and fabricated lab claims.

Run from repository root:

```bash
node --test research/reasoning-controller-v1-2026-12-11/reasoning-controller.test.mjs
```

## Important limitation

The current knowledge pack stores prose statements, differentials, follow-up questions, evidence classes, and sources. It does **not** yet provide a normalized disease-by-disease set of discriminating feature IDs, required signs, negative findings, or confirmation-test IDs. The controller deliberately requires these structured fields rather than pretending they can be safely inferred from prose. The next subphase is to curate that mapping for the four crops, with source-level provenance and review.

## Evaluation gate before model integration

- Freeze the 40-case run and scorer as historical artifacts; do not overwrite them.
- Create a new held-out set whose answer key is hidden from the model and retrieval prompt.
- Add paired cases where one new sign should change the ranking, and counterfactual cases where a sign is explicitly absent.
- Have a plant pathologist review the rubric and adjudicate outputs blind to baseline/injected condition.
- Score unsupported certainty, fabricated tests, wrong-crop leakage, failure to abstain, and harmful false positives separately; do not collapse these into one lexical score.
- Compare retrieval-only prompt, prompt plus controller, and baseline with identical model/settings.
- Report latency and abstention coverage alongside correctness. Do not use a high aggregate score to hide any critical fabricated-confirmation error.

## Exit criteria

No production integration until the controller demonstrates, on held-out and independently reviewed cases, that it:
- does not turn retrieved claims into findings;
- never invents tests or official confirmation;
- revises rankings appropriately when discriminating evidence changes;
- abstains on underspecified and open-set cases;
- preserves source provenance and crop boundaries.

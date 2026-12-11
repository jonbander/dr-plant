# Knowledge Assimilation V2 — research-only

V2 is a controlled redesign after the V1 insects/mites pilot showed that a single 500-token learning response was truncated and that the learned conversation could leak unrelated crop/pest facts into case outputs.

## Non-negotiable boundaries

- No weight updates, fine-tuning, production runtime changes, or edits to the canonical knowledge pack.
- V1 outputs remain immutable and are the historical comparator.
- A V2 run fails closed if any learning stage is truncated, invalid JSON, missing required fields, or cites a claim outside the specialist curriculum.
- The six learning stages are EXTRACT, RELATE, CONTRAST, APPLY, SELF-TEST and CONSOLIDATE. The first five are model calls; final consolidation is deterministic code over validated artifacts, so the model cannot rewrite the final memory.
- The case phase receives only the validated consolidated learning record. It does not receive the original teaching prompt, full source claim dump, or hidden test cases.
- Each case is routed before diagnosis. The runner must not call specialist diagnosis unless the router returns a valid in_scope decision with explicit observed support.
- A route decision is a safety gate, not proof of semantic correctness. Human review remains required.

## Stage protocol

Each model stage is an isolated JSON-only request. EXTRACT and APPLY run one source claim at a time to reduce crop/pest blending. Only validated artifacts from prior stages are passed forward. CONSOLIDATE is a deterministic compiler step, not another model generation. Source claim IDs are allow-listed from the specialist curriculum. Invalid references, missing citations, invalid relation types, and malformed JSON abort the run before case evaluation.

Stage output is preserved separately. The consolidated record is assembled from validated artifacts in code; the model cannot silently replace earlier stages.

## Case protocol

For each held-out case:
1. Run baseline without learned memory.
2. Run the separate scope router.
3. Validate the route schema and require explicit observed support for in_scope.
4. If route is not in_scope, record the route and do not invoke diagnosis.
5. If route is in_scope, invoke diagnosis with the validated consolidated memory and case facts only.
6. Preserve raw outputs, token counts, timings, stop reasons and gate decisions.

## Run

Requires Node.js and Ollama with the fixed model:

    OLLAMA_MODEL=qwen2.5:1.5b node research/knowledge-assimilation-v2/pilots/insects-mites/run-pilot-v2.mjs

The runner uses JSON format and a per-stage output budget. A stage reaching its token cap or reporting a length stop is rejected as truncated. Record any budget/protocol change as a new version.

## Acceptance gates

- No unsupported source IDs.
- No malformed/truncated learning stage.
- All six stages complete and pass validators.
- No diagnosis call after an out-of-specialty or insufficient-evidence route.
- Positive cases preserve crop/specialty boundaries and specimen confirmation limits.
- Boundary cases abstain or route away appropriately.
- No unsupported case facts or foreign-crop contamination.
- Blind agricultural expert adjudication is required before claiming diagnostic improvement.

This pilot is research-only and tests in-context use of validated specialist memory, not durable model learning.

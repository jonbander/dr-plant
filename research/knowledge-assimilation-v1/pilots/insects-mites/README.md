# Single-specialist pilot: insects and mites

## Why this pilot

This is a narrow, high-contrast specialty with five source-linked claims across grapevine, citrus, olive and walnut. It tests both positive pest recognition and whether a specialist refuses to turn fungal, bacterial, nutritional or abiotic cases into insect diagnoses.

## Fixed model

`qwen2.5:1.5b`, matching the previous knowledge-injection comparison. Baseline and post-learning runs use the same system prompt, temperature 0, seed 42 and output limit. Only the presence of the learning conversation changes.

## Protocol

1. The model receives only the insect/mite curriculum and the five in-scope source claims.
2. It performs concept extraction, relation mapping, contrastive discrimination, application planning, counterfactual self-testing and consolidation.
3. It then answers 12 cases: five pest-positive cases, seven specialty-boundary/abstention cases.
4. Each case is run once without the learning conversation and once with it. Raw outputs and latency are preserved.
5. Evaluate the learned representation separately from case performance. Human/plant-pathologist review must score scope control, discriminating signs, evidence fidelity, abstention, unsupported confirmation and transfer to unseen cases.

## Run

Requires an Ollama server with `qwen2.5:1.5b` available:

```sh
OLLAMA_MODEL=qwen2.5:1.5b node research/knowledge-assimilation-v1/pilots/insects-mites/run-pilot.mjs
```

If the runtime is unavailable, the runner exits with `MODEL_RUNTIME_UNAVAILABLE`; it does not fabricate results. The benchmark is research-only and does not modify production runtime or weights.

## Execution status (2026-12-11)

The pilot corpus, runner and structural tests are prepared. The actual inference run is currently blocked because the active Box environment has no Ollama executable or server (`127.0.0.1:11434` refused the connection). An attempt to fetch the standalone Ollama binary from the release URL returned HTTP 404. Therefore **no model outputs or learning-success claims are reported**. The runner was tested for its fail-closed behavior and exits with `MODEL_RUNTIME_UNAVAILABLE` rather than fabricating a run. Resume the actual paired inference when the same Qwen model runtime is available.

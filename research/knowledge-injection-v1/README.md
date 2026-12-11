# Research-only knowledge injection experiment V1

This folder contains a reversible lexical retrieval baseline for the four-crop theoretical reference.

- Corpus: `knowledge/plant-pathology/knowledge-pack-v1.json` (29 source-linked claims).
- Retriever: `retrieve.mjs`.
- Prompt-context formatter: `build-context.mjs` (returns only retrieved claims with uncertainty and source boundaries).
- Tests: `retrieve.test.mjs`.
- No production application import, model runtime, weights, labels or manifest is changed.
- The retriever returns source-linked claims with differential alternatives, follow-up observations and explicit limits. It must not emit a diagnosis by itself.
- It supports Arabic and English retrieval terms. The scoring is lexical and intentionally simple; it is a baseline, not a semantic embedding model.
- If no crop is supplied, the crop is unknown, or no claim matches, the tool abstains.

Run with Node.js 22:

```sh
node --test research/knowledge-injection-v1/retrieve.test.mjs
node research/knowledge-injection-v1/retrieve.mjs grapevine "بقع زيتية وزغب أبيض"
```

## Experiment comparison

Compare:
1. no injected knowledge (baseline);
2. top-k source-linked retrieval context;
3. direct full-context injection from the four-crop dossiers.

Measure correct differential inclusion, unsupported certainty, useful abstention, retrieval precision, source traceability and response latency. Do not use the old semi-blind image pilots as independent blind tests. This experiment is text-only and cannot establish field accuracy.

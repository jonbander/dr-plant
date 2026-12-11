# Specialist knowledge assimilation V1 — research only

This phase replaces the idea of injecting a flat list of retrieved paragraphs with a controlled learning/assimilation curriculum for separate specialist models.

## What it does

- Partitions the canonical 29-claim knowledge pack into five logical specialist curricula: fungal/oomycete pathology, insects/mites, bacterial/viral pathology, nutrition/abiotic stress, and diagnostic safety. Crop/field context is a shared metadata layer, not a sixth disease expert.
- Produces a specialist-specific learning protocol with six passes: concept extraction, relationship mapping, contrastive discrimination, application to fresh cases, counterfactual self-testing, and consolidation.
- Requires every learned concept/rule/relation to retain source claim IDs.
- Rejects out-of-specialty source leakage and unsupported learned items.
- Preserves unknowns and unresolved differences rather than filling gaps with invented facts.

## Important distinction

A prompt or retrieval injection does **not** permanently teach model weights. This pipeline creates structured specialist learning material and a supervised process for testing whether a model can internalize and apply it in-context. Persistent model learning would require a separately evaluated training/adaptation stage. No weights, runtime, production routing, or canonical knowledge pack are changed here.

## Run

```sh
node research/knowledge-assimilation-v1/build-specialist-curricula.mjs
node --test research/knowledge-assimilation-v1/assimilation.test.mjs
```

The generated `specialist-curricula-v1.json` is a derived research artifact. It must be regenerated from the canonical knowledge pack, not edited by hand.

## Gate before model calls or training

1. Review specialist assignment coverage and cross-specialty concepts.
2. Validate all generated learning records against source IDs and the schema.
3. Run teach → explain-back → contrast → unseen-case application → counterfactual test.
4. Score semantic correctness, source fidelity, false confirmation, crop leakage, abstention and latency independently.
5. Only then compare candidate models or consider adapter/weight training.

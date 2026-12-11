# 56 — Research-only retrieval injection V1: implementation and first checks (2026-12-11)

## 1. Research artifact

Created isolated folder research/knowledge-injection-v1/:
- README.md — experiment boundaries and run instructions.
- retrieve.mjs — dependency-free lexical retrieval baseline.
- retrieve.test.mjs — Node built-in test cases.
- Corpus: knowledge/plant-pathology/knowledge-pack-v1.json, 29 claims with Arabic/English retrieval terms.

The retriever requires an explicit crop, normalizes Arabic letters/diacritics, scores exact bilingual retrieval phrases and token overlap, filters out other crops, and returns source pointers, differential alternatives, follow-up observations and limits. If crop is missing/unknown, query is empty, or no supported claim matches, it abstains.

This is a research-only helper. It is not imported by React, not wired into the current app, not connected to any production classifier and not a diagnosis engine.

## 2. First behavioral checks

The scoring/normalization logic was executed against the fetched GitHub knowledge-pack JSON in an isolated JavaScript runtime, then tuned with exact discriminators for basal cane lesions, serpentine mines and mixed causes. A 14-case retrieval regression suite was added to the Node test file.

| Query | Expected claim | Retrieval result |
|---|---|---|
| Arabic grape oily spots + white underside growth | GRAPE-DOWNY-001 | Correct claim ranked first |
| Arabic citrus serpentine mines | CITRUS-LEAFMINER-001 | Correct claim ranked first |
| Walnut Xanthomonas bacterial blight | WALNUT-XAJ-001 | Correct claim ranked first |
| Arabic olive peacock eye / circular black spots | OLIVE-PEACOCK-001 | Correct claim ranked first |
| Olive branch wilt + Xylella/Verticillium | Both OLIVE-VERTICILLIUM-001 and OLIVE-XYLELLA-001 | Both returned in top 3; tied score, Verticillium sorted first |
| Unknown crop | No claim | Correct abstention |
| Empty query | No claim | Correct abstention |
| Citrus leafminer query while crop=walnut | No citrus claim | Cross-crop filtering passed |

- Across the 14 synthetic written cases, all 14 expected leading claims ranked first after tuning.
- All 23 expected differential claims were present within the top 5 results.
- The initial olive vascular query retained both Verticillium and Xylella in the top 3, preserving the intended differential.
- Unknown/empty abstention: 2/2.
- Cross-crop leakage check: passed.
- The committed Node regression suite now includes all 14 cases; the full Node test command and repository CI were not executed in this tool session.

The committed Node test file mirrors these checks, but a full repository test/CI run was not executed in this tool session. Do not claim those tests passed in GitHub Actions.

## 3. Interpretation

The lexical baseline can retrieve relevant source-linked theory and preserve uncertainty fields. It is not semantic search and may rank related differentials together; this is desirable for ambiguous syndromes but can reduce top-1 precision. It does not establish that an LLM will use retrieved context correctly.

## 4. Next experiment stages

1. Add a compact prompt-context formatter that passes only top-k claims, alternatives, limits and source references to an LLM; keep it detached from production.
2. Compare no injection vs retrieval injection vs full-context injection on the same 14 written cases.
3. Score differential coverage, unsupported certainty, correct abstention, source traceability and latency.
4. Add a semantic retrieval option only if lexical retrieval misses relevant cases; avoid paid APIs and model keys.
5. Do not alter main runtime, production manifest, labels or weights. Do not start image-model training; Phase 0 image-data gates remain NO-GO.

## 5. Status

Research-only knowledge injection V1 started. The theoretical reference remains closed for its defined scope. The current runtime and all model weights remain unchanged. Track B field validation remains open.


## 6. Executed test result — Box Node runtime

Command: `node --test research/knowledge-injection-v1/retrieve.test.mjs`

Result: **11 passed, 0 failed** (Node v24.21.0). The first run after adding HLB Arabic cues surfaced an outdated expected top-1 in the earlier regression case; the expected result was corrected to HLB because asymmetric midrib mottle plus psyllids made it the intended leading differential, with nutrient deficiency retained as an alternative. The rerun passed all 11 tests. The CLI context builder was also run on an Arabic HLB-like description; it returned HLB first, nutrient deficiency second, and included the requirement for validated molecular testing and the regional-status limitation.


## 7. Broader repository engineering checks — 2026-12-11

After installing project dependencies temporarily in Box (the repository has a Bun lockfile but Bun was unavailable in this workspace; no npm lockfile is tracked), broader checks were executed: app unit tests **60/60 passed**; Python script tests **28/28 passed**; knowledge catalog validation passed (**15 disease records, 27 datasets**); TypeScript `tsc --noEmit` passed; production Vite build passed. Vite emitted a non-blocking warning regarding `__dirname` in the native config loader. These checks do not compare LLM answer quality under no-injection/retrieval/full-context conditions. Generated local package-lock was removed; no app/runtime/weights/labels/manifest changes were committed. See dossier 57 for the engineering record.

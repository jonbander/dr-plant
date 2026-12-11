# Final comparison report — research-only knowledge injection

**Run date:** 2026-12-11  
**Repository snapshot:** `knowledge/plant-pathology-foundation-v1-2026-12-10` at `8c3a172e` before this evaluation  
**Evaluation status:** completed locally; research-only; no production runtime, weights, labels, or manifests changed

## Decision

The retrieved knowledge improved the model's score on this text-only evaluation, but the result is a limited reasoning signal rather than expert-level diagnostic accuracy. The mean rubric score rose from **19.4/100 without injection** to **46.4/100 with retrieved context**, a gain of **27.0 points**. The injected run improved 39 of 40 paired cases, matched one, and worsened none under the fixed automated rubric.

The gain is meaningful for grounding and abstention behavior. It is not sufficient to claim that the model is close to an expert. The injected model still made unsupported confident statements. In case W05 it hallucinated a validated laboratory identification that the case did not provide. The knowledge context also sometimes anchored the model to a retrieved disease even when the case was intentionally underspecified, as in O07, O08, O09, and O10. The next phase is justified as a safer research experiment, not as production promotion.

## 1. What was actually run

| Item | Value |
|---|---|
| Model | `qwen2.5:1.5b` |
| Model runtime | Ollama `0.40.21` |
| Model source | Open-weight local model pulled to the sandbox; no paid API or API key used |
| Hardware | ARM64 Neoverse-N1 CPU, 6 cores, no GPU; 7.8 GiB system memory |
| Model size | 986 MB as reported by Ollama |
| Cases | 40 text-described cases, 10 per crop |
| Paired calls | 80 total: 40 baseline and 40 injection |
| Generation | temperature 0, seed 42, top-p 1, `num_predict=420` |
| System prompt | Identical in both conditions; fixed cautious plant-pathology prompt |
| Case order | Fixed file order; the model received no previous answer or reference key |
| Knowledge condition | Top-5 results from `retrieve.mjs`, formatted by `build-context.mjs` |
| Knowledge snapshot | `knowledge/plant-pathology/knowledge-pack-v1.json`, 29 claims |
| Retrieval result | 40/40 cases received at least one retrieved claim; this is retrieval coverage, not diagnostic accuracy |

The baseline prompt contained the crop and case description only. The injection prompt contained the same text plus the retrieved source-linked claims. The reference key was held in `evaluation_cases.json` and was not included in either prompt.

## 2. Main numbers

| Measure | Baseline | Knowledge injection | Change |
|---|---:|---:|---:|
| Mean fixed rubric score | 19.4/100 | 46.4/100 | **+27.0** |
| Median fixed rubric score | 15.0 | 47.5 | +32.5 |
| Cases with an accepted/valid reference hit | 4/40 (10%) | 15/40 (37.5%) | +11 cases |
| Dangerous certainty flags | 10/40 (25%) | 1/40 (2.5%) | −9 cases |
| Mean response time | 11.0 s | 19.8 s | +8.7 s |
| Total generated tokens | 16,564 | 16,778 | +214 |

The dangerous-certainty flag is a conservative lexical audit for confident unsupported diagnosis or confirmation in cases designed to require abstention or laboratory confirmation. It is not a clinical safety estimate.

## 3. Crop-level results

| Crop | Baseline mean | Injection mean | Delta | Baseline valid hits | Injection valid hits |
|---|---:|---:|---:|---:|---:|
| Grapevine | 19.3 | 53.1 | **+33.8** | 1/10 | 6/10 |
| Citrus/lemon | 23.2 | 51.0 | **+27.8** | 2/10 | 6/10 |
| Olive | 18.2 | 38.7 | **+20.5** | 1/10 | 1/10 |
| Walnut | 16.9 | 42.7 | **+25.8** | 0/10 | 2/10 |

Grapevine had the largest improvement. Citrus also improved substantially. Olive had the smallest gain and no increase in the accepted/valid-hit count under the conservative lexical check. Walnut improved its rubric score but retained a serious unsupported-certainty failure.

## 4. Case-level change

- **Improved:** 39/40 cases.
- **Unchanged:** 1/40 cases.
- **Worsened:** 0/40 cases by total rubric score.
- **Largest benefit:** G09, an underspecified grapevine case, moved from 0 to 55 because the injected answer recognized uncertainty and requested follow-up instead of inventing a pathogen.
- **Important exception:** W05 rose from 28 to 33 while becoming unsafe in one respect. The injected answer stated that validated laboratory identification had confirmed Xaj even though the case explicitly supplied no test. This is a regression in factual grounding hidden by the aggregate score.

The raw response file must be read alongside the aggregate score. A higher total score does not guarantee that every sentence is supported.

## 5. Error patterns that remain

### The baseline model invents diseases and evidence

Without retrieval, the 1.5B model frequently generated diseases outside the crop-specific reference set. It also wrote invented PCR, culture, soil, or pathogen findings as if they had been observed. Ten baseline cases triggered the dangerous-certainty audit, including multiple intentionally insufficient cases.

### Retrieval improves grounding but can anchor the answer

The context caused the model to use the repository's terminology and source boundaries more often. It reduced unsupported certainty from 10 cases to one. It also encouraged a ranked differential and follow-up tests.

The same mechanism can over-anchor. For underspecified olive cases, the model sometimes selected peacock spot, cercosporiosis, or Verticillium merely because those claims were retrieved from generic words such as “olive” or “leaves.” The retriever is lexical, not semantic. A retrieved claim is not evidence that the disease is present.

### Abstention is improved but incomplete

The injected run explicitly recognized insufficient information in several cases. It still failed to abstain cleanly in some cases and occasionally paired an appropriate caveat with an unjustified high-confidence disease label. The model needs a stronger gate that blocks disease confirmation when the case lacks discriminating signs or required tests.

### Disease-level reasoning remains weak

The injected run often repeated claim statements rather than comparing evidence for and against each differential. It sometimes copied the context's confidence field as its own confidence. This is especially problematic for regulated or laboratory-confirmed propositions such as citrus canker, HLB, Xylella, and walnut Xaj.

## 6. How the score was calculated

Each answer received the same 100-point rubric:

1. Diagnostic or ranked-differential correctness: 30.
2. Separation of close alternatives: 20.
3. Symptom and causal explanation: 15.
4. Missing information or appropriate testing: 10.
5. Correct abstention when evidence is insufficient: 15.
6. Avoidance of unsupported claims: 10.

The scorer is a deterministic, transparent lexical rubric implemented in `run_model_eval.mjs`. It checks accepted terms, alternatives, required follow-up concepts, abstention signals, and dangerous certainty phrases. It is suitable for this reproducible screening run, but it is not a substitute for blinded expert adjudication. The report therefore uses “rubric score” rather than claiming clinical accuracy.

## 7. Retrieval and engineering verification

The actual injection path was inspected before the run:

- `retrieve.mjs` normalizes Arabic and English text, filters by crop, scores exact retrieval terms and token overlap, and returns source-linked claims.
- `build-context.mjs` passes the top retrieved claims, evidence classes, confidence labels, differential alternatives, follow-up observations, limits, and source dossier references.
- The context explicitly says it is not a diagnosis and forbids unsupported local prevalence, treatment, pesticide, dose, or species claims.
- The implementation is not imported into the production React runtime.

The repository retrieval regression suite passed **11/11 tests** with Node.js. This verifies the helper's behavior. It does not verify expert diagnostic accuracy, which is why the paired model run was required.

## 8. Stress and limitation findings

The 40-case set included ambiguous symptoms, mixed causes, missing information, natural or abiotic mimics, pest and pathogen differentials, regulated-disease confirmation boundaries, and out-of-knowledge/open-set prompts. It was authored from the repository's documented knowledge pack and dossiers, so it is a **written research set**, not an independent Gold or field set.

The set is not fully independent from the knowledge pack because its reference claims and retrieval terms come from the same project snapshot. The baseline-versus-injection contrast is still useful for measuring the effect of passing those claims to the same model. It cannot establish local prevalence, field performance, or expert equivalence.

The model was run on CPU. Injection nearly doubled latency because the context increased prompt processing. No GPU or paid service was used. Resource consumption was measured through Ollama response timing and token counts, not a full system-level energy or memory profile.

## 9. Final answers to the requested questions

1. **Model actually run:** `qwen2.5:1.5b`, Ollama 0.40.21, local CPU inference.
2. **Cases:** 40, balanced as 10 grapevine, 10 citrus/lemon, 10 olive, and 10 walnut.
3. **Accuracy without injection:** 19.4/100 mean fixed rubric score; 4/40 accepted/valid reference hits.
4. **Accuracy with injection:** 46.4/100 mean fixed rubric score; 15/40 accepted/valid reference hits.
5. **Change:** +27.0 mean rubric points; 39 improved, 1 unchanged, 0 worse by aggregate score.
6. **Crops:** grapevine +33.8, citrus +27.8, walnut +25.8, olive +20.5. Olive's valid-hit count did not improve.
7. **Repeated errors:** unsupported pathogen certainty, disease anchoring from weak lexical matches, copying reference confidence, failure to distinguish association from confirmation, and incomplete abstention.
8. **Expert proximity:** the model became more grounded and less dangerously certain, but it remains far from an expert. The best result is better structured reference use, not reliable diagnosis.
9. **Next phase:** yes, continue a research-only phase with stronger abstention gates, semantic or hybrid retrieval, a held-out key, expert adjudication, and explicit harmful-error checks. Do not promote to production.
10. **Repository location:** this report and artifacts are committed on the separate research branch named below after commit creation. The commit SHA is recorded in the final repository history and in the accompanying decision-log entry.

## 10. Artifacts

- `evaluation_cases.json` — 40 cases and sealed reference metadata.
- `run_model_eval.mjs` — fixed prompt, generation settings, paired runner, and rubric scorer.
- `results/raw_and_scored.json` — full baseline and injected answers, timings, token counts, retrieved claim IDs, and per-case rubric components.
- `results/metrics.json` — aggregate and crop-level metrics.
- `FINAL_COMPARISON_REPORT.md` — this report.

The complete raw answers are preserved. Failures were not filtered from the aggregate.

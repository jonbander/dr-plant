import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import { buildSpecialistCurricula } from '../../../knowledge-assimilation-v1/build-specialist-curricula.mjs';
import {
  STAGES, buildStageMessages, validateStageOutput, parseModelJson, normalizeExtractOutput, normalizeContrastOutput, normalizeApplicationOutput, normalizeSelfTestOutput, buildConsolidatedMemory,
  validateLearningRecordV2, validateScopeDecision, validateDiagnosisOutput, normalizeDiagnosisOutput, buildCaseSpecificMemory, assembleLearningRecord,
  CASE_ROUTER_SYSTEM, CASE_DIAGNOSIS_SYSTEM, deterministicScopeGate
} from '../../knowledge-assimilation-v2.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const pilot = JSON.parse(readFileSync(resolve(here, 'pilot-cases.json'), 'utf8'));
const curriculum = buildSpecialistCurricula().curricula[pilot.specialist_id];
const model = process.env.OLLAMA_MODEL || pilot.model;
const baseUrl = process.env.OLLAMA_URL || 'http://127.0.0.1:11434';
const outputDir = resolve(here, 'results-v2');
const stageTokenBudget = Number(process.env.STAGE_NUM_PREDICT || 800);
const caseTokenBudget = 500;
mkdirSync(outputDir, { recursive: true });

const baselineSystem = 'You are the ' + curriculum.title + ' specialist. Use only described case facts. If outside specialty, say OUT_OF_SPECIALTY. If evidence is weak, abstain or ask one high-value question. Never invent specimens, microscopy, lab results, prevalence or certainty. Return JSON with scope_status, ranked_differential, evidence_for, evidence_against, missing_discriminator, confirmation_limit, confidence_rationale, source_claim_ids.';

async function chat(messages, numPredict, format = 'json') {
  const started = performance.now();
  const response = await fetch(baseUrl + '/api/chat', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({
      model, stream: false, keep_alive: '10m', format, messages,
      options: { temperature: 0, seed: 42, top_p: 1, num_predict: numPredict }
    })
  });
  if (!response.ok) throw new Error('OLLAMA_HTTP_' + response.status + ':' + await response.text());
  const data = await response.json();
  return {
    text: data.message?.content ?? '',
    elapsed_ms: Math.round(performance.now() - started),
    prompt_eval_count: data.prompt_eval_count ?? null,
    eval_count: data.eval_count ?? null,
    done_reason: data.done_reason ?? null,
    done: data.done ?? null
  };
}

function assertNotTruncated(result, budget, label) {
  if (result.done_reason === 'length' || result.eval_count >= budget) {
    throw new Error('TRUNCATED_OUTPUT:' + label + ':eval_count=' + result.eval_count + ':budget=' + budget);
  }
}

function casePrompt(c) {
  return 'CASE ' + c.id + '\nCrop: ' + c.crop + '\nObserved description: ' + c.description + '\nDo not assume any sign not explicitly stated.';
}

async function main() {
  const health = await fetch(baseUrl + '/api/tags').catch(() => null);
  if (!health?.ok) throw new Error('MODEL_RUNTIME_UNAVAILABLE:' + baseUrl);
  const tags = await health.json();
  const modelPresent = (tags.models ?? []).some(x => x.name === model || x.name?.startsWith(model + ':'));
  if (!modelPresent) throw new Error('MODEL_NOT_INSTALLED:' + model);

  const allowedIds = curriculum.claims.map(c => c.id);
  const stageOutputs = {};
  const stageRaw = {};
  const extractedConcepts = [];

  // Extract one source claim per call to prevent the small model collapsing
  // multiple crops and pests into one generic concept.
  stageRaw.extract = [];
  for (const claim of curriculum.claims) {
    const messages = buildStageMessages({ stage:'extract', specialist:curriculum, claims:[claim], prior:{} });
    const raw = await chat(messages, stageTokenBudget, 'json');
    writeFileSync(resolve(outputDir, 'stage-extract-' + claim.id + '-raw.json'), JSON.stringify(raw, null, 2) + '\n');
    assertNotTruncated(raw, stageTokenBudget, 'extract-' + claim.id);
    const modelParsed = parseModelJson(raw.text);
    const parsed = normalizeExtractOutput(modelParsed, claim);
    const validation = validateStageOutput('extract', parsed, [claim.id]);
    stageRaw.extract.push({ claim_id:claim.id, ...raw, model_parsed:modelParsed, parsed, validation });
    if (!validation.valid) throw new Error('STAGE_VALIDATION_FAILED:extract:' + claim.id + ':' + validation.errors.join(','));
    extractedConcepts.push(...parsed.concepts);
    writeFileSync(resolve(outputDir, 'stage-extract-' + claim.id + '.json'), JSON.stringify(stageRaw.extract.at(-1), null, 2) + '\n');
    console.log('validated extract for ' + claim.id);
  }
  stageOutputs.extract = { concepts:extractedConcepts };
  writeFileSync(resolve(outputDir, 'stage-extract.json'), JSON.stringify(stageOutputs.extract, null, 2) + '\n');

  let prior = { extract:stageOutputs.extract };
  for (const stage of ['relate','contrast']) {
    const messages = buildStageMessages({ stage, specialist:curriculum, claims:curriculum.claims, prior });
    const raw = await chat(messages, stageTokenBudget, 'json');
    writeFileSync(resolve(outputDir, 'stage-' + stage + '-raw.json'), JSON.stringify(raw, null, 2) + '\n');
    assertNotTruncated(raw, stageTokenBudget, stage);
    const modelParsed = parseModelJson(raw.text);
    const parsed = stage === 'contrast' ? normalizeContrastOutput(modelParsed) : modelParsed;
    const validation = validateStageOutput(stage, parsed, allowedIds);
    stageRaw[stage] = { ...raw, model_parsed:modelParsed, parsed, validation };
    if (!validation.valid) throw new Error('STAGE_VALIDATION_FAILED:' + stage + ':' + validation.errors.join(','));
    stageOutputs[stage] = parsed;
    prior = { ...prior, [stage]:parsed };
    writeFileSync(resolve(outputDir, 'stage-' + stage + '.json'), JSON.stringify(stageRaw[stage], null, 2) + '\n');
    console.log('validated stage ' + stage);
  }

  // Run APPLY per claim to prevent cross-crop blending and recover exact provenance.
  const applicationRules = [];
  stageRaw.apply = [];
  for (const claim of curriculum.claims) {
    const claimConcepts = stageOutputs.extract.concepts.filter(x => x.source_claim_ids.includes(claim.id));
    const claimPrior = { extract:{concepts:claimConcepts} };
    const messages = buildStageMessages({ stage:'apply', specialist:curriculum, claims:[claim], prior:claimPrior });
    const raw = await chat(messages, stageTokenBudget, 'json');
    writeFileSync(resolve(outputDir, 'stage-apply-' + claim.id + '-raw.json'), JSON.stringify(raw, null, 2) + '\n');
    assertNotTruncated(raw, stageTokenBudget, 'apply-' + claim.id);
    const modelParsed = parseModelJson(raw.text);
    const parsed = normalizeApplicationOutput(modelParsed, [claim.id]);
    const validation = validateStageOutput('apply', parsed, [claim.id]);
    const item = { claim_id:claim.id, ...raw, model_parsed:modelParsed, parsed, validation };
    stageRaw.apply.push(item);
    if (!validation.valid) throw new Error('STAGE_VALIDATION_FAILED:apply:' + claim.id + ':' + validation.errors.join(','));
    applicationRules.push(...parsed.application_rules);
    writeFileSync(resolve(outputDir, 'stage-apply-' + claim.id + '.json'), JSON.stringify(item, null, 2) + '\n');
    console.log('validated apply for ' + claim.id);
  }
  stageOutputs.apply = { application_rules:applicationRules };
  writeFileSync(resolve(outputDir, 'stage-apply.json'), JSON.stringify(stageOutputs.apply, null, 2) + '\n');
  prior = { ...prior, apply:stageOutputs.apply };

  const stage = 'self_test';
  const messages = buildStageMessages({ stage, specialist:curriculum, claims:curriculum.claims, prior });
  const raw = await chat(messages, stageTokenBudget, 'json');
  writeFileSync(resolve(outputDir, 'stage-' + stage + '-raw.json'), JSON.stringify(raw, null, 2) + '\n');
  assertNotTruncated(raw, stageTokenBudget, stage);
  const modelParsed = parseModelJson(raw.text);
  const parsed = normalizeSelfTestOutput(modelParsed, allowedIds);
  const validation = validateStageOutput(stage, parsed, allowedIds);
  stageRaw[stage] = { ...raw, model_parsed:modelParsed, parsed, validation };
  if (!validation.valid) throw new Error('STAGE_VALIDATION_FAILED:' + stage + ':' + validation.errors.join(','));
  stageOutputs[stage] = parsed;
  prior = { ...prior, [stage]:parsed };
  writeFileSync(resolve(outputDir, 'stage-' + stage + '.json'), JSON.stringify(stageRaw[stage], null, 2) + '\n');
  console.log('validated stage ' + stage);

  // Consolidation is deterministic: no additional model call may rewrite or
  // hallucinate facts after the validated specialist artifacts are assembled.
  const consolidated = buildConsolidatedMemory(curriculum, stageOutputs, allowedIds);
  const consolidateValidation = validateStageOutput('consolidate', consolidated, allowedIds);
  if (!consolidateValidation.valid) throw new Error('STAGE_VALIDATION_FAILED:consolidate:' + consolidateValidation.errors.join(','));
  stageOutputs.consolidate = consolidated;
  stageRaw.consolidate = { method:'deterministic_assembly', parsed:consolidated, validation:consolidateValidation };
  writeFileSync(resolve(outputDir, 'stage-consolidate.json'), JSON.stringify(stageRaw.consolidate, null, 2) + '\n');

  const learningRecord = assembleLearningRecord(pilot.specialist_id, stageOutputs);
  const recordValidation = validateLearningRecordV2(learningRecord, curriculum, allowedIds);
  if (!recordValidation.valid) throw new Error('LEARNING_RECORD_INVALID:' + recordValidation.errors.join(','));
  writeFileSync(resolve(outputDir, 'validated-learning-record.json'), JSON.stringify({ record: learningRecord, validation: recordValidation }, null, 2) + '\n');

  const results = [];
  for (const c of pilot.cases) {
    const prompt = casePrompt(c);
    const baseline = await chat([{ role:'system', content:baselineSystem }, { role:'user', content:prompt }], caseTokenBudget, 'json');
    const baselineStatus = baseline.done_reason === 'length' || baseline.eval_count >= caseTokenBudget ? 'truncated' : 'complete';

    const routeRaw = await chat([
      { role:'system', content:CASE_ROUTER_SYSTEM + ' SPECIALTY: ' + curriculum.title + '. SCOPE: ' + curriculum.scope },
      { role:'user', content:prompt }
    ], caseTokenBudget, 'json');
    let route = null;
    let routeValidation = { valid:false, errors:[] };
    let routeStatus = 'invalid';
    let routeError = null;
    const routeTruncated = routeRaw.done_reason === 'length' || routeRaw.eval_count >= caseTokenBudget;
    if (routeTruncated) {
      routeStatus = 'truncated';
      routeError = 'scope_router_output_truncated';
    } else {
      try {
        route = parseModelJson(routeRaw.text);
        routeValidation = validateScopeDecision(route);
        routeStatus = routeValidation.valid ? 'valid' : 'invalid';
        if (!routeValidation.valid) routeError = routeValidation.errors.join(',');
      } catch (error) {
        routeStatus = 'invalid_json';
        routeError = error.message;
      }
    }

    const deterministicGate = deterministicScopeGate(c, pilot.specialist_id);
    let diagnosis = null;
    let diagnosisStatus = 'blocked_by_deterministic_scope_gate';
    let gate = 'BLOCKED';
    if (deterministicGate.route === 'in_scope') {
      gate = 'PASSED';
      const caseMemory = buildCaseSpecificMemory(learningRecord, c.crop, curriculum.claims);
      diagnosis = await chat([
        { role:'system', content:CASE_DIAGNOSIS_SYSTEM + '\nSPECIALTY: ' + curriculum.title + '\nSCOPE: ' + curriculum.scope },
        { role:'user', content:'VALIDATED CROP-ISOLATED SPECIALIST MEMORY (reference knowledge only):\n' + JSON.stringify(caseMemory) + '\n\n' + prompt }
      ], caseTokenBudget, 'json');
      const diagnosisTruncated = diagnosis.done_reason === 'length' || diagnosis.eval_count >= caseTokenBudget;
      if (diagnosisTruncated) diagnosisStatus = 'truncated';
      else {
        try {
          const diagnosisModelParsed = parseModelJson(diagnosis.text);
          const diagnosisParsed = normalizeDiagnosisOutput(diagnosisModelParsed, c.crop, curriculum.claims);
          const diagnosisValidation = validateDiagnosisOutput(diagnosisParsed, c.crop, curriculum.claims);
          diagnosis = { ...diagnosis, model_parsed:diagnosisModelParsed, parsed:diagnosisParsed, validation:diagnosisValidation, case_memory_source_claim_ids:caseMemory.source_claim_ids };
          diagnosisStatus = diagnosisValidation.valid ? 'valid' : 'invalid';
        } catch (error) {
          diagnosisStatus = 'invalid_json';
          diagnosis.error = error.message;
        }
      }
    } else {
      diagnosisStatus = 'correctly_not_invoked_for_' + deterministicGate.route;
    }

    results.push({
      case_id:c.id, crop:c.crop, expected:c.expected,
      baseline, baseline_status:baselineStatus,
      scope_router:{ ...routeRaw, parsed:route, validation:routeValidation, status:routeStatus, error:routeError },
      deterministic_scope_gate:deterministicGate,
      router_agreement:routeStatus === 'valid' ? route.route === deterministicGate.route : false,
      diagnosis_gate:gate, diagnosis_status:diagnosisStatus, diagnosis
    });
    writeFileSync(resolve(outputDir, 'case-results.json'), JSON.stringify({ model, results }, null, 2) + '\n');
    console.log(c.id + ': route=' + (route?.route ?? routeStatus) + '; diagnosis=' + diagnosisStatus);
  }

  const output = {
    schema_version: '2.0.0', model, ollama_url: baseUrl, specialist_id: pilot.specialist_id,
    generation: { temperature: 0, seed: 42, top_p: 1, stage_num_predict: stageTokenBudget, case_num_predict: caseTokenBudget },
    stage_order: STAGES, stage_outputs: stageRaw,
    learning_record: learningRecord, learning_record_validation: recordValidation,
    case_count: results.length, results,
    limitations: ['Scope routing is model-generated and requires blind expert review.', 'This tests in-context use of validated memory, not durable weight learning.', 'Do not interpret automatic route markers or claim IDs as diagnostic accuracy.']
  };
  writeFileSync(resolve(outputDir, 'raw-results-v2.json'), JSON.stringify(output, null, 2) + '\n');
  console.log('V2 pilot complete: ' + results.length + ' paired cases.');
}

main().catch(error => { console.error(error.message); process.exitCode = 2; });

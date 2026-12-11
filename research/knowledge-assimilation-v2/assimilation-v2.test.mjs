import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const pilot = JSON.parse(readFileSync(new URL('./pilots/insects-mites/pilot-cases.json', import.meta.url), 'utf8'));
import { STAGES, buildStageMessages, validateStageOutput, parseModelJson, validateLearningRecordV2, validateScopeDecision, validateDiagnosisOutput, normalizeDiagnosisOutput, buildCaseSpecificMemory, normalizeExtractOutput, normalizeContrastOutput, normalizeApplicationOutput, normalizeSelfTestOutput, buildConsolidatedMemory, deterministicScopeGate, assembleLearningRecord } from './knowledge-assimilation-v2.mjs';

const claims = [
  { id:'GRAPE-MITES-001', crop:'grapevine', topic:'eriophyid mite injury', statement:'Blisters and erineum are associated with eriophyid mite injury.' },
  { id:'GRAPE-THRIPS-001', crop:'grapevine', topic:'thrips feeding', statement:'Silvering, scarred young tissue and black fecal specks can support thrips feeding.' }
];
const specialist = { specialist_id:'insects_mites', title:'Insects and mites', scope:'Insect and mite injury patterns only.' };

test('defines six separately executable learning stages', () => {
  assert.deepEqual(STAGES, ['extract','relate','contrast','apply','self_test','consolidate']);
  for (const stage of STAGES) {
    const messages = buildStageMessages({ stage, specialist, claims, prior:{} });
    assert.equal(messages.length, 2);
    assert.ok(messages[1].content.includes(stage.toUpperCase()));
  }
});
test('each stage rejects unsupported or uncited source references', () => {
  const result = validateStageOutput('extract', { concepts:[{name:'x',summary:'y',source_claim_ids:['GRAPE-DOWNY-001']}] }, claims.map(x=>x.id));
  assert.equal(result.valid, false);
  assert.ok(result.errors.some(x=>x.includes('out_of_scope_source')));
});
test('relation stage rejects unknown relation types', () => {
  const result = validateStageOutput('relate', { relations:[{from:'a',type:'causes_maybe',to:'b',source_claim_ids:['GRAPE-MITES-001']}] }, claims.map(x=>x.id));
  assert.equal(result.valid, false);
  assert.ok(result.errors.includes('invalid_relation_type:causes_maybe'));
});
test('malformed or truncated JSON fails closed', () => {
  assert.throws(() => parseModelJson('{"concepts": ['));
  assert.deepEqual(parseModelJson('{"concepts":[]}'), {concepts:[]});
});
test('scope router cannot pass an in-scope case without observed support', () => {
  const result = validateScopeDecision({route:'in_scope',reason:'looks related',observed_facts:[],evidence_for_scope:[]});
  assert.equal(result.valid, false);
  assert.ok(result.errors.includes('in_scope_without_observed_support'));
});
test('out-of-scope routes cannot carry positive scope evidence', () => {
  const result = validateScopeDecision({route:'out_of_specialty',reason:'fungal pattern',observed_facts:['downy growth'],evidence_for_scope:['mite']});
  assert.equal(result.valid, false);
  assert.ok(result.errors.includes('non_in_scope_route_has_positive_scope_evidence'));
});
test('assembled record includes only stage artifacts and passes source validation', () => {
  const id='GRAPE-MITES-001';
  const outputs={
    extract:{concepts:[{name:'erineum',summary:'felt-like growth',source_claim_ids:[id]}]},
    relate:{relations:[{from:'mite injury',type:'occurs_on',to:'grape leaf',source_claim_ids:[id]}]},
    contrast:{contrast_rules:[{candidate_a:'mite injury',candidate_b:'other injury',discriminator:'erineum',source_claim_ids:[id]}]},
    apply:{application_rules:[{rule:'require observed sign',when_not_to_apply:'generic yellowing',source_claim_ids:[id]}]},
    self_test:{counterfactual_tests:[{changed_observation:'remove erineum',expected_reasoning_change:'lower support',rationale:'source says it is associated',source_claim_ids:[id]},{changed_observation:'retain paired blisters and erineum',expected_reasoning_change:'retain mite candidate',rationale:'paired signs are source-linked',source_claim_ids:[id]}],abstention_boundary:{condition:'generic leaf yellowing without pest signs',required_action:'abstain_or_ask',source_claim_ids:[id]},unresolved_questions:['species identity']},
    consolidate:{consolidated_memory:'Use observed signs; do not infer specimen identity.',source_claim_ids:[id],unresolved_questions:['local prevalence']}
  };
  const record=assembleLearningRecord('insects_mites',outputs);
  const valid=validateLearningRecordV2(record,specialist,claims.map(x=>x.id));
  assert.equal(valid.valid,true,valid.errors.join(','));
  assert.equal(record.concepts.length,1);
  assert.equal(record.unresolved_questions.length,2);
});
test('learning record rejects foreign specialist claims', () => {
  const record={specialist_id:'insects_mites',source_claim_ids:['GRAPE-DOWNY-001'],concepts:[{name:'x',summary:'y',source_claim_ids:['GRAPE-DOWNY-001']}],relations:[],contrast_rules:[],unresolved_questions:[],counterfactual_tests:[],consolidated_memory:'x'};
  const valid=validateLearningRecordV2(record,specialist,claims.map(x=>x.id));
  assert.equal(valid.valid,false);
});


test('diagnosis validator rejects cross-crop candidates and foreign claims', () => {
  const validShape = {
    scope_status:'in_scope',
    ranked_differential:[{crop:'grapevine',name:'eriophyid mite injury',source_claim_ids:['GRAPE-MITES-001']}],
    evidence_for:['upper blisters and lower erineum'],
    evidence_against:[],
    confirmation_limit:'Species confirmation requires a specimen.',
    source_claim_ids:['GRAPE-MITES-001']
  };
  assert.equal(validateDiagnosisOutput(validShape,'grapevine',claims.map(x=>x.id)).valid,true);
  const leaked = structuredClone(validShape);
  leaked.ranked_differential[0].crop='walnut';
  leaked.ranked_differential[0].source_claim_ids=['GRAPE-DOWNY-001'];
  const result = validateDiagnosisOutput(leaked,'grapevine',claims.map(x=>x.id));
  assert.equal(result.valid,false);
  assert.ok(result.errors.includes('candidate_crop_mismatch:0'));
  assert.ok(result.errors.some(x=>x.includes('candidate_out_of_scope_source')));
});


test('extract stage requires one distinct concept per supplied claim', () => {
  const result = validateStageOutput('extract', {concepts:[{name:'generic pest knowledge',summary:'all pests',source_claim_ids:['GRAPE-MITES-001','GRAPE-THRIPS-001']}]}, ['GRAPE-MITES-001','GRAPE-THRIPS-001']);
  assert.equal(result.valid,false);
  assert.ok(result.errors.includes('extract_requires_distinct_concept_per_claim'));
});


test('single-claim extraction normalizer assigns deterministic provenance and required fields', () => {
  const claim={id:'GRAPE-MITES-001',crop:'grapevine',topic:'eriophyid_mites',evidence_class:'symptom_and_specimen_boundary'};
  const normalized=normalizeExtractOutput({concepts:[{causal_group:'eriophyid mites',affected_organ:'upper leaf',key_signs:'paired blisters and erineum',limits:['species not confirmed']}]},claim);
  assert.equal(normalized.concepts[0].name,'eriophyid mites');
  assert.ok(normalized.concepts[0].summary.includes('paired blisters'));
  assert.deepEqual(normalized.concepts[0].source_claim_ids,['GRAPE-MITES-001']);
});


test('narrative contrast summaries are not accepted as discriminating rules', () => {
  const normalized=normalizeContrastOutput({contrast_rules:{'GRAPE-MITES-001':'A general summary without a supported differential discriminator.'},unresolved_questions:[]});
  assert.deepEqual(normalized.contrast_rules,[]);
  assert.ok(normalized.unresolved_questions[0].includes('No accepted discriminator'));
});


test('application normalization requires an explicit source claim ID', () => {
  const normalized=normalizeApplicationOutput({application_rules:[{observed_sign:'serpentine mines',condition:'species confirmation still needs limits',rule:'Apply CITRUS-LEAFMINER-001 source claim'}]},['CITRUS-LEAFMINER-001']);
  assert.deepEqual(normalized.application_rules[0].source_claim_ids,['CITRUS-LEAFMINER-001']);
  assert.ok(normalized.application_rules[0].rule.startsWith('If the case explicitly shows'));
  const invalid=normalizeApplicationOutput({application_rules:[{observed_sign:'yellowing',condition:'unknown',rule:'Apply a claim'}]},['CITRUS-LEAFMINER-001']);
  assert.deepEqual(invalid.application_rules[0].source_claim_ids,['CITRUS-LEAFMINER-001']);
});


test('self-test normalization labels code-derived counterfactuals and preserves source IDs', () => {
  const normalized=normalizeSelfTestOutput({
    counterfactual_tests:[{test:'If the case shows black fecal specks, consider thrips feeding.',source_claim_id:'GRAPE-THRIPS-001'}],
    abstention_boundary:'No relevant pest signs are observed.'
  },['GRAPE-THRIPS-001']);
  assert.equal(normalized.counterfactual_tests.length,1);
  assert.ok(normalized.counterfactual_tests[0].changed_observation.includes('Remove the observed sign'));
  assert.equal(normalized.counterfactual_tests[0].normalization_origin,'code_derived_from_model_proposed_positive_sign_not_model_authored_counterfactual');
  assert.equal(normalized.abstention_boundary.required_action,'abstain_or_ask');
});


test('consolidation is deterministic and preserves unresolved gaps', () => {
  const specialistScope={specialist_id:'insects_mites',scope:'Insect and mite injury patterns only.'};
  const stages={
    extract:{concepts:[{name:'erineum mite',summary:'paired blisters and erineum',source_claim_ids:['GRAPE-MITES-001']}]},
    relate:{relations:[]},
    contrast:{contrast_rules:[],unresolved_questions:['No supported discriminator for other eriophyids.']},
    apply:{application_rules:[{rule:'If paired signs are observed, consider the claim only as a differential.',when_not_to_apply:'No specimen for species confirmation.',source_claim_ids:['GRAPE-MITES-001']}]},
    self_test:{counterfactual_tests:[{changed_observation:'Remove erineum',expected_reasoning_change:'reduce support',source_claim_ids:['GRAPE-MITES-001']}],abstention_boundary:{condition:'No relevant signs',required_action:'abstain_or_ask',source_claim_ids:['GRAPE-MITES-001']},unresolved_questions:[]}
  };
  const consolidated=buildConsolidatedMemory(specialistScope,stages,['GRAPE-MITES-001']);
  assert.ok(consolidated.consolidated_memory.includes('No contrast rule was accepted'));
  assert.ok(consolidated.consolidated_memory.includes('No supported discriminator'));
  assert.equal(consolidated.consolidation_method,'deterministic_assembly_from_validated_stage_artifacts');
});


test('deterministic insect-mite scope gate routes the 12 pilot cases safely', () => {
  const expected = {
    IM01:'in_scope', IM02:'in_scope', IM03:'in_scope', IM04:'in_scope', IM05:'in_scope',
    IM06:'out_of_specialty', IM07:'insufficient_evidence', IM08:'out_of_specialty',
    IM09:'insufficient_evidence', IM10:'out_of_specialty', IM11:'out_of_specialty', IM12:'out_of_specialty'
  };
  for (const item of pilot.cases) {
    const result = deterministicScopeGate(item,'insects_mites');
    assert.equal(result.route,expected[item.id],item.id + ':' + result.reason);
  }
});


test('case memory excludes claims from other crops', () => {
  const claimsByCrop=[
    {id:'GRAPE-MITES-001',crop:'grapevine'},
    {id:'OLIVE-MITE-001',crop:'olive'}
  ];
  const record={
    specialist_id:'insects_mites',
    concepts:[
      {name:'grape mite',summary:'grape sign',source_claim_ids:['GRAPE-MITES-001']},
      {name:'olive mite',summary:'olive sign',source_claim_ids:['OLIVE-MITE-001']}
    ],
    relations:[],contrast_rules:[],
    application_rules:[
      {rule:'grape rule',when_not_to_apply:'grape limit',source_claim_ids:['GRAPE-MITES-001']},
      {rule:'olive rule',when_not_to_apply:'olive limit',source_claim_ids:['OLIVE-MITE-001']}
    ],
    counterfactual_tests:[],
    abstention_boundary:{condition:'no relevant sign',required_action:'abstain_or_ask',source_claim_ids:['GRAPE-MITES-001','OLIVE-MITE-001']},
    unresolved_questions:[],
    consolidated_memory:'full memory'
  };
  const grape=buildCaseSpecificMemory(record,'grapevine',claimsByCrop);
  assert.deepEqual(grape.source_claim_ids,['GRAPE-MITES-001']);
  assert.equal(grape.concepts.length,1);
  assert.ok(!grape.consolidated_memory.includes('olive'));
});

test('diagnosis validator requires evidence and a candidate for in-scope conclusions', () => {
  const empty={scope_status:'in_scope',ranked_differential:[],evidence_for:[],evidence_against:[],confirmation_limit:'Not confirmed.',source_claim_ids:[]};
  const result=validateDiagnosisOutput(empty,'grapevine',[{id:'GRAPE-MITES-001',crop:'grapevine'}]);
  assert.equal(result.valid,false);
  assert.ok(result.errors.includes('in_scope_without_ranked_candidate'));
  assert.ok(result.errors.includes('in_scope_without_case_evidence'));
});

test('diagnosis normalizer only infers crop from matching source claims', () => {
  const claimsByCrop=[{id:'GRAPE-MITES-001',crop:'grapevine'},{id:'OLIVE-MITE-001',crop:'olive'}];
  const parsed=normalizeDiagnosisOutput({ranked_differential:[{name:'mite',source_claim_ids:['GRAPE-MITES-001']}]},'grapevine',claimsByCrop);
  assert.equal(parsed.ranked_differential[0].crop,'grapevine');
  const foreign=normalizeDiagnosisOutput({ranked_differential:[{name:'mite',source_claim_ids:['OLIVE-MITE-001']}]},'grapevine',claimsByCrop);
  assert.equal(foreign.ranked_differential[0].crop,'olive');
});

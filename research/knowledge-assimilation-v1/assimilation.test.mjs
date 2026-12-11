import test from 'node:test';
import assert from 'node:assert/strict';
import { buildSpecialistCurricula, validateLearningRecord } from './build-specialist-curricula.mjs';

const result = buildSpecialistCurricula();

test('builds five separate specialist curricula from the canonical pack', () => {
  assert.equal(result.specialist_count, 5);
  assert.ok(result.shared_crop_context.crops.includes('walnut'));
  assert.ok(result.curricula.insects_mites.claims.some(c => c.id === 'GRAPE-MITES-001'));
  assert.ok(result.curricula.insects_mites.claims.some(c => c.id === 'CITRUS-LEAFMINER-001'));
  assert.ok(!result.curricula.insects_mites.claims.some(c => c.id === 'GRAPE-DOWNY-001'));
  assert.ok(result.curricula.fungal_oomycete.claims.some(c => c.id === 'GRAPE-DOWNY-001'));
  assert.ok(!result.curricula.fungal_oomycete.claims.some(c => c.id === 'GRAPE-THRIPS-001'));
});

test('every crop-specific claim is assigned to at least one appropriate specialist', () => {
  const ids = new Set(Object.values(result.curricula).flatMap(x => x.claims.map(c => c.id)));
  for (const id of ['GRAPE-DOWNY-001','CITRUS-LEAFMINER-001','WALNUT-XAJ-001','OLIVE-MITE-001','CITRUS-NUTRIENT-001','CROSS-OPENSET-001']) assert.ok(ids.has(id), id);
});

test('learning protocol teaches relations, contrastive reasoning and counterfactual self-testing', () => {
  const prompt = result.curricula.insects_mites.learning_protocol;
  for (const phrase of ['RELATE:', 'CONTRAST:', 'APPLY:', 'SELF-TEST:', 'Never convert a retrieved reference statement into a case observation']) assert.ok(prompt.includes(phrase));
});

test('validator rejects specialist leakage and unsupported concepts', () => {
  const curriculum = result.curricula.insects_mites;
  const invalid = validateLearningRecord({ specialist_id:'insects_mites', source_claim_ids:['GRAPE-DOWNY-001'], concepts:[{name:'x',summary:'x',source_claim_ids:['GRAPE-DOWNY-001']}], relations:[], contrast_rules:[], unresolved_questions:[] }, curriculum);
  assert.equal(invalid.valid, false);
  assert.ok(invalid.errors.some(x => x.includes('out_of_scope_source')));
});

test('validator accepts fully source-grounded specialist records', () => {
  const curriculum = result.curricula.insects_mites;
  const id = curriculum.claims[0].id;
  const valid = validateLearningRecord({ specialist_id:'insects_mites', source_claim_ids:[id], concepts:[{name:'pest sign',summary:'grounded',source_claim_ids:[id]}], relations:[], contrast_rules:[], unresolved_questions:[] }, curriculum);
  assert.equal(valid.valid, true);
});

import test from 'node:test';
import assert from 'node:assert/strict';
import {
  getSymptomCandidateId,
  getSymptomPatternLabel,
  getSymptomTriageOutcome,
  isSymptomPatternAvailableForSelection,
  SYMPTOM_PATTERN_OPTIONS,
} from './symptomTriage';
import { CROPS_DATABASE, DISEASES_DATABASE } from '../data/cropsAndDiseases';

test('grape leaf patterns map only to their corresponding candidate records', () => {
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'white_powder'), 'grape_powdery_mildew');
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'downy_oil'), 'grape_downy_mildew');
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'blister_swell'), 'grape_leaf_blister_mite');
});

test('grape symptom patterns are not assigned to non-leaf organs or unrelated patterns', () => {
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'fruit', 'white_powder'), null);
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'target_rings'), null);
});

test('citrus leafminer and gummosis require matching symptom and plant part', () => {
  assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', 'silver_mines'), 'citrus_leafminer_syria');
  assert.equal(getSymptomCandidateId('citrus_syrian', 'stem', 'gummosis_sap'), 'citrus_gummosis_syria');
  assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', 'gummosis_sap'), null);
  assert.equal(getSymptomCandidateId('citrus_syrian', 'fruit', 'silver_mines'), null);
});

test('crop-specific patterns do not leak into unrelated crops', () => {
  assert.equal(getSymptomCandidateId('tomato', 'leaves', 'silver_mines'), null);
  assert.equal(getSymptomCandidateId('olive', 'leaves', 'white_powder'), null);
});

test('known leaf patterns map to olive, walnut, tomato, and wheat candidates', () => {
  assert.equal(getSymptomCandidateId('olive', 'leaves', 'target_rings'), 'olive_peacock_spot_syria');
  assert.equal(getSymptomCandidateId('walnut', 'leaves', 'target_rings'), null);
  assert.equal(getSymptomCandidateId('tomato', 'leaves', 'target_rings'), 'tomato_early_blight_syria');
  assert.equal(getSymptomCandidateId('wheat', 'leaves', 'rust_stripes'), 'wheat_stripe_rust_syria');
});

test('uncertain or unmatched patterns stay undetermined', () => {
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'unknown'), null);
  assert.equal(getSymptomCandidateId('unknown_crop', 'leaves', 'white_powder'), null);
  assert.equal(getSymptomPatternLabel('unknown'), 'شكل آخر / لست متأكداً');
  assert.equal(getSymptomPatternLabel('not-a-pattern'), 'نمط غير محدد');
});

test('citrus scab requires raised corky wart symptoms on leaves or fruit', () => {
  assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', 'citrus_scab_warts'), 'citrus_scab_syria');
  assert.equal(getSymptomCandidateId('citrus_syrian', 'fruit', 'citrus_scab_warts'), 'citrus_scab_syria');
  assert.equal(getSymptomCandidateId('citrus_syrian', 'stem', 'citrus_scab_warts'), null);
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'citrus_scab_warts'), null);
  assert.equal(getSymptomCandidateId('olive', 'leaves', 'citrus_scab_warts'), null);
});

test('morphological symptoms are represented independently from color', () => {
  const ids = SYMPTOM_PATTERN_OPTIONS.map((item) => item.id);
  for (const id of ['leaf_curl_up', 'leaf_curl_down', 'leaf_wrinkling', 'leaf_crumpling', 'leaf_puckering', 'leaf_twisting', 'leaf_cupping', 'vein_distortion', 'leaf_narrowing', 'surface_roughness']) {
    assert.ok(ids.includes(id as typeof ids[number]), `missing morphology symptom: ${id}`);
    assert.notEqual(getSymptomPatternLabel(id), 'نمط غير محدد');
  }
});

test('generic leaf deformation never becomes an automatic disease diagnosis', () => {
  for (const id of ['leaf_curl_up', 'leaf_curl_down', 'leaf_wrinkling', 'leaf_crumpling', 'leaf_puckering', 'leaf_twisting', 'vein_distortion', 'leaf_brittleness']) {
    assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', id), null);
    assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', id), null);
    assert.equal(getSymptomCandidateId('olive', 'leaves', id), null);
  }
});


test('paired upper blisters and lower erineum map to the grape erineum mite reference only', () => {
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'erineum_pair'), 'grape_leaf_blister_mite');
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'fruit', 'erineum_pair'), null);
  assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', 'erineum_pair'), null);
  assert.equal(getSymptomCandidateId('olive', 'leaves', 'erineum_pair'), null);
});


test('seasonal walnut leaf senescence is a normal-state differential, never a disease candidate', () => {
  assert.equal(getSymptomCandidateId('walnut', 'leaves', 'seasonal_leaf_senescence'), null);
  assert.equal(getSymptomCandidateId('french_grape_leaf', 'leaves', 'seasonal_leaf_senescence'), null);
  assert.equal(getSymptomCandidateId('citrus_syrian', 'leaves', 'seasonal_leaf_senescence'), null);
  assert.equal(getSymptomPatternLabel('seasonal_leaf_senescence'), 'اصفرار وتساقط أوراق الجوز في الخريف بعد اكتمال الموسم');
});

test('seasonal leaf-fall selection is available only for walnut leaves', () => {
  assert.equal(isSymptomPatternAvailableForSelection('seasonal_leaf_senescence', 'walnut', 'leaves'), true);
  assert.equal(isSymptomPatternAvailableForSelection('seasonal_leaf_senescence', 'walnut', 'fruit'), false);
  assert.equal(isSymptomPatternAvailableForSelection('seasonal_leaf_senescence', 'walnut', 'stem'), false);
  assert.equal(isSymptomPatternAvailableForSelection('seasonal_leaf_senescence', 'french_grape_leaf', 'leaves'), false);
  assert.equal(isSymptomPatternAvailableForSelection('seasonal_leaf_senescence', 'citrus_syrian', 'leaves'), false);
  // Every other pattern keeps its previous availability.
  assert.equal(isSymptomPatternAvailableForSelection('white_powder', 'tomato', 'fruit'), true);
  assert.equal(isSymptomPatternAvailableForSelection('unknown', 'olive', 'leaves'), true);
});

test('triage outcome applies seasonal leaf fall only to walnut leaves', () => {
  assert.deepEqual(
    getSymptomTriageOutcome('walnut', 'leaves', 'seasonal_leaf_senescence'),
    { kind: 'seasonal_walnut_leaf_fall' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('walnut', 'fruit', 'seasonal_leaf_senescence'),
    { kind: 'undetermined' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('walnut', 'stem', 'seasonal_leaf_senescence'),
    { kind: 'undetermined' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('french_grape_leaf', 'leaves', 'seasonal_leaf_senescence'),
    { kind: 'undetermined' },
  );
});

test('triage outcome preserves candidate mapping and abstains for unsupported combinations', () => {
  assert.deepEqual(
    getSymptomTriageOutcome('french_grape_leaf', 'leaves', 'white_powder'),
    { kind: 'candidate', candidateId: 'grape_powdery_mildew' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('french_grape_leaf', 'fruit', 'white_powder'),
    { kind: 'undetermined' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('walnut', 'leaves', 'unknown'),
    { kind: 'undetermined' },
  );
  assert.deepEqual(
    getSymptomTriageOutcome('unknown_crop', 'leaves', 'white_powder'),
    { kind: 'undetermined' },
  );
});

test('every symptom candidate maps to an existing disease for the same crop', () => {
  for (const crop of CROPS_DATABASE) {
    for (const part of ['leaves', 'stem', 'fruit'] as const) {
      for (const pattern of SYMPTOM_PATTERN_OPTIONS) {
        const outcome = getSymptomTriageOutcome(crop.id, part, pattern.id);
        if (outcome.kind !== 'candidate') continue;
        const disease = DISEASES_DATABASE.find((item) => item.id === outcome.candidateId);
        assert.ok(disease, `missing disease record ${outcome.candidateId} for ${crop.id}/${part}/${pattern.id}`);
        assert.ok(
          disease.targetCropIds.includes(crop.id),
          `${outcome.candidateId} does not target ${crop.id}`,
        );
      }
    }
  }
});

test('crop disease lists reference existing disease records for that crop', () => {
  const diseaseIds = DISEASES_DATABASE.map((disease) => disease.id);
  assert.equal(new Set(diseaseIds).size, diseaseIds.length, 'duplicate disease id in DISEASES_DATABASE');
  for (const crop of CROPS_DATABASE) {
    for (const diseaseId of crop.commonDiseaseIds) {
      const disease = DISEASES_DATABASE.find((item) => item.id === diseaseId);
      assert.ok(disease, `${crop.id} references missing disease ${diseaseId}`);
      assert.ok(
        disease.targetCropIds.includes(crop.id),
        `${diseaseId} is listed for ${crop.id} but does not target it`,
      );
    }
  }
});

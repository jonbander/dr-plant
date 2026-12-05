import test from 'node:test';
import assert from 'node:assert/strict';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { getModelAssetContract, MODEL_ROUTES, selectModelRoute } from './modelRouter';
import type { OnnxClassLabel } from './onnxDiseaseClassifier';
import { CROPS_DATABASE } from '../data/cropsAndDiseases';

test('unknown crop abstains instead of selecting a model', () => {
  const result = selectModelRoute({ crop: undefined });
  assert.equal(result.status, 'unknown_crop');
  assert.equal(result.primary, undefined);
});

test('unsupported crop stays on the legacy screening path', () => {
  const crop = CROPS_DATABASE.find(item => item.id === 'tomato');
  const result = selectModelRoute({ crop });
  assert.equal(result.status, 'unsupported_crop');
  assert.equal(result.alternatives.length, 0);
});

test('lemon context prefers the lemon specialist over broad citrus', () => {
  const crop = CROPS_DATABASE.find(item => item.id === 'citrus_syrian');
  const result = selectModelRoute({ crop, context: 'lemon', allowResearchModels: true });
  assert.equal(result.status, 'selected');
  assert.equal(result.primary?.id, 'lemon-v3');
  assert.deepEqual(result.alternatives.map(route => route.id), ['citrus-field-v3', 'plantvillage-full-v2']);
});

test('general citrus defaults to the field specialist, not the broad PlantVillage model', () => {
  const crop = CROPS_DATABASE.find(item => item.id === 'citrus_syrian');
  const result = selectModelRoute({ crop, allowResearchModels: true });
  assert.equal(result.status, 'selected');
  assert.equal(result.primary?.id, 'citrus-field-v3');
  assert.deepEqual(result.alternatives.map(route => route.id), ['lemon-v3', 'plantvillage-full-v2']);
});

test('grape selects the five-class specialist while retaining the broad model as a separate alternative', () => {
  const crop = CROPS_DATABASE.find(item => item.id === 'french_grape_leaf');
  const result = selectModelRoute({ crop, allowResearchModels: true });
  assert.equal(result.status, 'selected');
  assert.equal(result.primary?.id, 'grape-fusion-v1');
  assert.deepEqual(result.alternatives.map(route => route.id), ['plantvillage-full-v2']);
});

test('research specialists are blocked by default', () => {
  const crop = CROPS_DATABASE.find(item => item.id === 'citrus_syrian');
  const result = selectModelRoute({ crop, context: 'citrus' });
  assert.equal(result.status, 'research_blocked');
  assert.equal(result.primary, undefined);
  assert.equal(result.alternatives[0].id, 'citrus-field-v3');
});

test('the registry keeps specialists separate and records real class counts', () => {
  assert.equal(MODEL_ROUTES.find(route => route.id === 'lemon-v3')?.classCount, 18);
  assert.equal(MODEL_ROUTES.find(route => route.id === 'citrus-field-v3')?.classCount, 4);
  assert.notEqual(
    MODEL_ROUTES.find(route => route.id === 'lemon-v3')?.classCount,
    MODEL_ROUTES.find(route => route.id === 'citrus-field-v3')?.classCount
  );
});

test('each specialist resolves its own audited artifact, labels, and preprocessing contract', () => {
  const expected: Record<string, readonly [string, string, number, 'stretch']> = {
    'plantvillage-full-v2': ['results/multicrop-plantvillage-v2/model-output-refined/plantvillage-full-multicrop-mobilenetv3-small-128.onnx', 'results/multicrop-plantvillage-v2/model-output-refined/labels.json', 38, 'stretch'],
    'grape-fusion-v1': ['results/grape-morphology-fusion-2026-11-26/grape-leaf-continual-finetune-candidate-160.onnx', 'results/grape-morphology-fusion-2026-11-26/labels.json', 5, 'stretch'],
    'lemon-v3': ['results/lemon-v3/lemon-v3-mobilenetv3-small-embedded.onnx', 'results/lemon-v3/labels.json', 18, 'stretch'],
    'citrus-field-v3': ['results/citrus-field-v3/citrus-field-v3-mobilenetv3-small-embedded.onnx', 'results/citrus-field-v3/labels.json', 4, 'stretch']
  } as const;
  for (const route of MODEL_ROUTES) {
    const contract = getModelAssetContract(route);
    assert.equal(contract.artifactPath, expected[route.id][0]);
    assert.equal(contract.labelsPath, expected[route.id][1]);
    assert.equal(contract.inputSize, expected[route.id][2] === 18 ? 128 : expected[route.id][2] === 4 ? 160 : expected[route.id][2] === 5 ? 160 : expected[route.id][2] === 38 ? 128 : 128);
    assert.equal(contract.resizeMode, expected[route.id][3]);
    assert.equal(contract.runtimeRunnable, false);
    assert.ok(contract.blockers.some(blocker => blocker.includes('labels')));
  }
  assert.equal(getModelAssetContract(MODEL_ROUTES.find(route => route.id === 'lemon-v3')!).externalDataPath, 'results/lemon-v3/lemon-v3-mobilenetv3-small.onnx.data');
  assert.equal(getModelAssetContract(MODEL_ROUTES.find(route => route.id === 'citrus-field-v3')!).externalDataPath, 'results/citrus-field-v3/citrus-field-v3-mobilenetv3-small.onnx.data');
});


test('all four research expert bundles are browser-served, class-count matched, and candidate-only', () => {
  for (const route of MODEL_ROUTES) {
    const folder = route.runtimeManifestPath!.replace('/models/', 'public/models/').replace('/manifest.json', '');
    const manifest = JSON.parse(readFileSync(join(folder, 'manifest.json'), 'utf8'));
    const labels = JSON.parse(readFileSync(join(folder, 'labels.json'), 'utf8'));
    const modelPath = route.artifactPath;
    assert.equal(manifest.enabled, true, `${route.id} research package must be enabled for explicit research opt-in`);
    assert.equal(manifest.reviewStatus, 'candidate');
    assert.equal(manifest.modelPath, route.runtimeModelPath);
    assert.equal(manifest.labelsPath, route.runtimeLabelsPath);
    assert.equal(manifest.inputSize, route.inputSize);
    assert.equal(manifest.resizeMode, route.resizeMode);
    assert.equal(labels.length, route.classCount);
    assert.ok(labels.every((label: OnnxClassLabel) => label.evidenceStatus === 'reference_only'));
    for (const cropId of route.cropIds) {
      assert.ok(labels.some((label: OnnxClassLabel) => label.cropId === cropId), `${route.id} lacks source classes for ${cropId}`);
    }
    assert.ok(existsSync(modelPath));
    assert.ok(statSync(modelPath).size > 1_000_000);
  }
  const productionManifest = JSON.parse(readFileSync('public/models/plant-disease/manifest.json', 'utf8'));
  const productionLabels = JSON.parse(readFileSync('public/models/plant-disease/labels.json', 'utf8'));
  assert.equal(productionManifest.enabled, false);
  assert.deepEqual(productionLabels, []);
});
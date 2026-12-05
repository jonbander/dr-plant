import test from 'node:test';
import assert from 'node:assert/strict';
import { chooseCropScopedClass, classifyPlantDiseaseWithOnnx, getInputDrawRect, stableSoftmax, validateOnnxModelManifest, validateRouteLabels, type OnnxClassLabel, type OnnxModelManifest } from './onnxDiseaseClassifier';
import { MODEL_ROUTES } from './modelRouter';

const baseManifest: OnnxModelManifest = {
  schemaVersion: 1,
  enabled: true,
  modelPath: '/models/plant-disease/model.onnx',
  labelsPath: '/models/plant-disease/labels.json',
  inputSize: 224,
  inputLayout: 'NCHW',
  channelOrder: 'RGB',
  normalization: 'image_net',
  resizeMode: 'center_crop',
  outputKind: 'logits',
  reviewStatus: 'candidate'
};

const classes: OnnxClassLabel[] = [
  { id: 'tomato_early_blight_syria', labelAr: 'اللفحة المبكرة في البندورة', cropId: 'tomato', diseaseId: 'tomato_early_blight_syria' },
  { id: 'grape_downy_mildew', labelAr: 'العفن الأسود في العنب', cropId: 'french_grape_leaf', diseaseId: 'grape_downy_mildew' }
];

test('softmax is numerically stable for large logits', () => {
  const result = stableSoftmax([10000, 10001, 9999]);
  assert.equal(result.length, 3);
  assert.ok(Math.abs(result.reduce((sum, value) => sum + value, 0) - 1) < 1e-9);
  assert.ok(result[1] > result[0] && result[0] > result[2]);
});

test('model cannot infer crop when no crop was selected', () => {
  const result = chooseCropScopedClass([0.9, 0.1], classes, 'auto', baseManifest);
  assert.equal(result.status, 'needs_crop');
});

test('candidate model never emits an accepted disease match', () => {
  const result = chooseCropScopedClass([0.99, 0.01], classes, 'tomato', baseManifest);
  assert.equal(result.status, 'candidate_only');
  assert.equal(result.label, 'اللفحة المبكرة في البندورة');
  assert.match(result.message, /غير مؤكدة/);
});

test('model classes are restricted to the selected crop', () => {
  const validated: OnnxModelManifest = {
    ...baseManifest,
    reviewStatus: 'validated',
    thresholdsReviewed: true,
    minimumProbability: 0.5,
    minimumMargin: 0.1,
    validationReportPath: '/models/plant-disease/validation-report.json'
  };
  const result = chooseCropScopedClass([0.2, 0.99], classes, 'tomato', validated);
  assert.equal(result.status, 'unsure');
});

test('unknown or cross-crop disease labels are ignored', () => {
  const validated: OnnxModelManifest = {
    ...baseManifest,
    reviewStatus: 'validated',
    thresholdsReviewed: true,
    minimumProbability: 0.5,
    minimumMargin: 0.1,
    validationReportPath: '/models/plant-disease/validation-report.json'
  };
  const unknownClasses = [
    { id: 'invented', labelAr: 'مرض غير معروف', cropId: 'tomato', diseaseId: 'not-in-database' }
  ];
  const result = chooseCropScopedClass([1], unknownClasses, 'tomato', validated);
  assert.equal(result.status, 'unsupported_crop');
});

test('route label contract rejects class-count mismatch and duplicate ids', () => {
  const route = MODEL_ROUTES.find(candidate => candidate.id === 'lemon-v3')!;
  assert.ok(validateRouteLabels(route, classes)?.includes('عدد التسميات'));
  const duplicate = Array.from({ length: route.classCount }, (_, index) => ({
    id: index === 0 ? 'same' : index === 1 ? 'same' : `label-${index}`,
    labelAr: `تسمية ${index}`,
    cropId: 'citrus_syrian'
  }));
  assert.ok(validateRouteLabels(route, duplicate)?.includes('معرفات مكررة'));
  const valid = Array.from({ length: route.classCount }, (_, index) => ({
    id: `label-${index}`, labelAr: `تسمية ${index}`, cropId: 'citrus_syrian'
  }));
  assert.equal(validateRouteLabels(route, valid), null);
});

test('stretch preprocessing matches square Resize((size,size)) used by exploratory training', () => {
  assert.deepEqual(getInputDrawRect(400, 200, 128, 'stretch'), { x: 0, y: 0, width: 128, height: 128 });
});

test('center-crop preprocessing preserves aspect ratio and crops overflow symmetrically', () => {
  const rect = getInputDrawRect(400, 200, 128, 'center_crop');
  assert.equal(rect.width, 256);
  assert.equal(rect.height, 128);
  assert.equal(rect.x, -64);
  assert.equal(rect.y, 0);
});

test('invalid source dimensions are rejected', () => {
  assert.throws(() => getInputDrawRect(0, 100, 128, 'stretch'));
});

test('manifest contract rejects invalid dimensions and unknown resize modes', () => {
  assert.equal(validateOnnxModelManifest(baseManifest), true);
  assert.equal(validateOnnxModelManifest({ ...baseManifest, inputSize: 0 }), false);
  assert.equal(validateOnnxModelManifest({ ...baseManifest, resizeMode: 'letterbox' }), false);
  assert.equal(validateOnnxModelManifest({ ...baseManifest, modelPath: 'relative.onnx' }), false);
});

test('research route declares a separate browser runtime bundle and does not use the production manifest', async () => {
  const route = MODEL_ROUTES.find(candidate => candidate.id === 'lemon-v3')!;
  assert.equal(route.runtimeManifestPath, '/models/research-experts/lemon-v3/manifest.json');
  assert.equal(route.runtimeModelPath, '/models/research-experts/lemon-v3/model.onnx');
  assert.equal(route.runtimeLabelsPath, '/models/research-experts/lemon-v3/labels.json');
});

test('all candidate experts have independent browser bundles but remain research gated', async () => {
  for (const route of MODEL_ROUTES) {
    assert.ok(route.runtimeManifestPath?.startsWith('/models/research-experts/'));
    assert.ok(route.runtimeModelPath?.startsWith('/models/research-experts/'));
    assert.ok(route.runtimeLabelsPath?.startsWith('/models/research-experts/'));
    assert.equal(route.lifecycle, 'research_only');
    assert.equal(route.labelMappingStatus, 'missing');
  }
});
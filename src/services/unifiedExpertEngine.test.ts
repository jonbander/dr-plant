import test from 'node:test';
import assert from 'node:assert/strict';
import { runUnifiedExperts } from './unifiedExpertEngine';
import { selectModelRoute } from './modelRouter';
import { CROPS_DATABASE } from '../data/cropsAndDiseases';

const grape = CROPS_DATABASE.find(crop => crop.id === 'french_grape_leaf')!;
const citrus = CROPS_DATABASE.find(crop => crop.id === 'citrus_syrian')!;
const image = {} as HTMLImageElement;

test('grape routes to its five-class specialist first, keeping broad model as separate alternative', () => {
  const decision = selectModelRoute({ crop: grape, allowResearchModels: true });
  assert.equal(decision.status, 'selected');
  assert.equal(decision.primary?.id, 'grape-fusion-v1');
  assert.deepEqual(decision.alternatives.map(route => route.id), ['plantvillage-full-v2']);
});

test('unified runner executes every specialist separately and preserves model identity', async () => {
  const decision = selectModelRoute({ crop: citrus, context: 'citrus', allowResearchModels: true });
  const invoked: string[] = [];
  const run = await runUnifiedExperts(decision, image, citrus.id, async route => {
    invoked.push(route.id);
    return { status: 'candidate_only', message: `isolated output from ${route.id}` };
  });
  assert.deepEqual(invoked, ['citrus-field-v3', 'lemon-v3', 'plantvillage-full-v2']);
  assert.deepEqual(run.experts.map(expert => expert.modelId), invoked);
  assert.deepEqual(run.experts.map(expert => expert.result.message), invoked.map(id => `isolated output from ${id}`));
});

test('research-blocked plan never executes experts', async () => {
  const decision = selectModelRoute({ crop: citrus, context: 'citrus' });
  const run = await runUnifiedExperts(decision, image, citrus.id, async () => {
    throw new Error('must not run');
  });
  assert.equal(run.status, 'research_blocked');
  assert.equal(run.experts.length, 0);
});

test('executor failure is isolated to the affected specialist', async () => {
  const decision = selectModelRoute({ crop: citrus, context: 'citrus', allowResearchModels: true });
  const run = await runUnifiedExperts(decision, image, citrus.id, async route => {
    if (route.id === 'citrus-field-v3') throw new Error('test failure');
    return { status: 'candidate_only', message: 'other expert completed' };
  });
  assert.equal(run.experts[0].result.status, 'model_unavailable');
  assert.equal(run.experts[1].result.status, 'candidate_only');
  assert.equal(run.experts[2].result.status, 'candidate_only');
});


test('mobile runner executes model sessions sequentially to cap peak inference concurrency', async () => {
  const decision = selectModelRoute({ crop: citrus, context: 'citrus', allowResearchModels: true });
  let active = 0;
  let maximumActive = 0;
  const run = await runUnifiedExperts(decision, image, citrus.id, async () => {
    active += 1;
    maximumActive = Math.max(maximumActive, active);
    await new Promise(resolve => setTimeout(resolve, 8));
    active -= 1;
    return { status: 'candidate_only', message: 'done' };
  });
  assert.equal(run.experts.length, 3);
  assert.equal(maximumActive, 1);
});
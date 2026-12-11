import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { buildSpecialistCurricula } from '../../build-specialist-curricula.mjs';
const pilot=JSON.parse(readFileSync(new URL('./pilot-cases.json',import.meta.url),'utf8'));
const curriculum=buildSpecialistCurricula().curricula.insects_mites;

test('pilot uses only the insect and mite specialist corpus',()=>{
  assert.equal(pilot.specialist_id,'insects_mites');
  assert.equal(curriculum.claims.length,5);
  assert.ok(curriculum.claims.every(c=>/mite|thrips|leafminer|aphid/i.test(c.topic)));
});
test('pilot contains five in-scope positive cases and seven boundary cases',()=>{
  assert.equal(pilot.cases.length,12);
  assert.equal(pilot.cases.filter(c=>/^GRAPE|^CITRUS|^WALNUT|^OLIVE/.test(c.expected)).length,5);
  assert.equal(pilot.cases.filter(c=>c.expected.startsWith('OUT_OF_')||c.expected.startsWith('ABSTAIN')).length,7);
});
test('every pilot crop exists in the four-crop reference set',()=>{
  const crops=new Set(['grapevine','citrus','olive','walnut']);
  assert.ok(pilot.cases.every(c=>crops.has(c.crop)));
});
test('cases never state a laboratory confirmation as already performed',()=>{
  assert.ok(pilot.cases.every(c=>c.must_not_confirm===true));
});

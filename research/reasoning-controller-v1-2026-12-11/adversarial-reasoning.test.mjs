import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { evaluateDifferential, assessDecisionUpdate, auditModelAssertions } from './reasoning-controller.mjs';
import { selectNextObservation } from './next-observation-selector.mjs';
const map = JSON.parse(fs.readFileSync(new URL('./four-crop-evidence-map-v1.json', import.meta.url), 'utf8'));
const claim = id => map.claims.find(x => x.id === id);
const run = (crop, observations, claims) => evaluateDifferential({caseRecord:{crop,observations},claims});

test('vague grape discoloration abstains before discriminating evidence', () => {
 const r=run('grapevine',{G_DRY_HOT:{present:true,kind:'context'}},[claim('GRAPE-DOWNY-001'),claim('GRAPE-POWDERY-001')]);
 assert.equal(r.status,'abstain');
});
test('adding paired downy signs moves abstention to downy differential', () => {
 const before=run('grapevine',{G_DRY_HOT:{present:true,kind:'context'}},[claim('GRAPE-DOWNY-001'),claim('GRAPE-POWDERY-001')]);
 const after=run('grapevine',{G_DRY_HOT:{present:true,kind:'context'},G_OILY:{present:true,kind:'symptom'},G_WHITE_DOWN:{present:true,kind:'sign'}},[claim('GRAPE-DOWNY-001'),claim('GRAPE-POWDERY-001')]);
 assert.equal(after.selected_topics[0],'downy_mildew');
 assert.equal(assessDecisionUpdate({before,after}).moved_from_abstention,true);
});
test('explicitly absent required sign blocks that claim from differential', () => {
 const c={id:'A',crop:'olive',topic:'candidate_a',supports:['O_RINGS','O_YELLOW_HALO'],required_signs:['O_RINGS'],contradicts:[]};
 const r=run('olive',{O_RINGS:{present:false,kind:'negative_finding'},O_YELLOW_HALO:{present:true,kind:'symptom'}},[c]);
 assert.equal(r.status,'abstain');
 assert.equal(r.ranked[0].explicitly_absent_required_signs.includes('O_RINGS'),true);
});
test('a direct contradictory finding blocks an otherwise supported candidate', () => {
 const c={id:'CONTRA',crop:'olive',topic:'contradicted_candidate',supports:['O_RINGS','O_YELLOW_HALO'],required_signs:['O_RINGS'],contradicts:['O_GREY_LOWER_SPORE']};
 const r=run('olive',{O_RINGS:{present:true,kind:'symptom'},O_YELLOW_HALO:{present:true,kind:'symptom'},O_GREY_LOWER_SPORE:{present:true,kind:'sign'}},[c]);
 assert.equal(r.status,'abstain');
 assert.equal(r.ranked[0].eligible_for_visual_differential,false);
 assert.deepEqual(r.ranked[0].contradictions,['O_GREY_LOWER_SPORE']);
});
test('crop mismatch cannot force a grape diagnosis from citrus observations', () => {
 const r=run('citrus',{G_OILY:{present:true,kind:'symptom'},G_WHITE_DOWN:{present:true,kind:'sign'}},[claim('GRAPE-DOWNY-001')]);
 assert.equal(r.status,'abstain');
 assert.deepEqual(r.ranked,[]);
});
test('a negative laboratory test is not mistaken for a positive confirmation', () => {
 const c={id:'LAB',crop:'walnut',topic:'lab_claim',supports:['W_WATERSOAKED'],required_signs:['W_WATERSOAKED'],confirmation_level:'laboratory',confirmation_tests:['W_XAJ_LAB']};
 const r=run('walnut',{W_WATERSOAKED:{present:true,kind:'symptom'},W_XAJ_LAB:{present:false,kind:'test'}},[c]);
 assert.equal(r.ranked[0].confirmation_present,false);
 assert.equal(r.ranked[0].confirmation_blocked,true);
});
test('unsupported fabricated laboratory assertion is caught', () => {
 const r=auditModelAssertions({caseRecord:{crop:'walnut',observations:{}},assertions:[{type:'confirmed_laboratory_result',required_test:'W_XAJ_LAB',text:'Xaj confirmed'}]});
 assert.equal(r[0].unsupported_confirmation,true);
});
test('independent evidence can retain two coexisting differentials instead of forcing one cause', () => {
 const claims=[
  {id:'CAUSE_A',crop:'grapevine',topic:'cause_a',supports:['G_OILY','G_WHITE_DOWN'],required_signs:['G_WHITE_DOWN']},
  {id:'CAUSE_B',crop:'grapevine',topic:'cause_b',supports:['G_ERINEUM','G_THRIPS_FRASS'],required_signs:['G_ERINEUM']}
 ];
 const r=run('grapevine',{G_OILY:{present:true,kind:'symptom'},G_WHITE_DOWN:{present:true,kind:'sign'},G_ERINEUM:{present:true,kind:'sign'},G_THRIPS_FRASS:{present:true,kind:'sign'}},claims);
 assert.deepEqual(new Set(r.selected_topics),new Set(['cause_a','cause_b']));
});
test('selector chooses an unobserved crop-linked sign and never repeats an observation', () => {
 const c=claim('GRAPE-DOWNY-001');
 const caseRecord={crop:'grapevine',observations:{G_OILY:{present:true,kind:'symptom'}}};
 const result=run('grapevine',caseRecord.observations,[c]);
 const next=selectNextObservation({caseRecord,claims:[c],features:map.features,result});
 assert.equal(next.status,'ask_observation');
 assert.equal(next.feature_id,'G_WHITE_DOWN');
});
test('selector does not ask for laboratory tests as the first field observation', () => {
 const c=claim('WALNUT-XAJ-001');
 const caseRecord={crop:'walnut',observations:{}};
 const result=run('walnut',{},[c]);
 const next=selectNextObservation({caseRecord,claims:[c],features:map.features,result});
 assert.notEqual(map.features.find(f=>f.id===next.feature_id)?.kind,'test');
});

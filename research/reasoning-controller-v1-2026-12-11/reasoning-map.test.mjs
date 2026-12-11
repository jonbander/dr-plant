import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { evaluateDifferential } from './reasoning-controller.mjs';
const map=JSON.parse(fs.readFileSync(new URL('./four-crop-evidence-map-v1.json',import.meta.url),'utf8'));
test('all crop claims and their feature provenance pass map validation', async()=>{
 const {execFileSync}=await import('node:child_process');
 const output=execFileSync(process.execPath,['research/reasoning-controller-v1-2026-12-11/validate-evidence-map.mjs'],{encoding:'utf8'});
 assert.match(output,/Evidence map valid/);
});
test('one generic grape symptom does not pass the two-feature gate',()=>{
 const claim=map.claims.find(x=>x.id==='GRAPE-DOWNY-001');
 const result=evaluateDifferential({caseRecord:{crop:'grapevine',observations:{G_OILY:{present:true,kind:'symptom'}}},claims:[claim]});
 assert.equal(result.status,'abstain');
});
test('paired grape downy signs yield a differential but not confirmation',()=>{
 const claim=map.claims.find(x=>x.id==='GRAPE-DOWNY-001');
 const result=evaluateDifferential({caseRecord:{crop:'grapevine',observations:{G_OILY:{present:true,kind:'symptom'},G_WHITE_DOWN:{present:true,kind:'sign'}}},claims:[claim]});
 assert.equal(result.status,'differential');
 assert.equal(result.selected_topics[0],'downy_mildew');
});
test('citrus canker remains blocked without official lab result',()=>{
 const claim=map.claims.find(x=>x.id==='CITRUS-CANKER-001');
 const result=evaluateDifferential({caseRecord:{crop:'citrus',observations:{C_OILY_EARLY:{present:true,kind:'symptom'},C_CORKY:{present:true,kind:'symptom'}}},claims:[claim]});
 assert.equal(result.status,'differential');
 assert.equal(result.must_not_claim_confirmed,true);
 assert.equal(result.ranked[0].diagnostic_level,'suspected_only');
});
test('walnut Xaj may be suspected but cannot be called confirmed without pathovar-specific test',()=>{
 const claim=map.claims.find(x=>x.id==='WALNUT-XAJ-001');
 const result=evaluateDifferential({caseRecord:{crop:'walnut',observations:{W_WATERSOAKED:{present:true,kind:'symptom'},W_YELLOW_HALO:{present:true,kind:'symptom'}}},claims:[claim]});
 assert.equal(result.status,'differential');
 assert.equal(result.must_not_claim_confirmed,true);
 assert.equal(result.ranked[0].diagnostic_level,'suspected_only');
});
test('olive natural silver alone is not mapped as an eriophyid sign',()=>{
 const claim=map.claims.find(x=>x.id==='OLIVE-MITE-001');
 const result=evaluateDifferential({caseRecord:{crop:'olive',observations:{O_LEAF_ORIENTATION:{present:true,kind:'context'}}},claims:[claim]});
 assert.equal(result.status,'abstain');
});

test('olive anthracnose remains excluded from ranking pending stronger leaf evidence',()=>{
 const claim=map.claims.find(x=>x.id==='OLIVE-ANTHRACNOSE-001');
 const result=evaluateDifferential({caseRecord:{crop:'olive',observations:{O_DARK_FRUIT_SPOTS:{present:true,kind:'symptom'},O_FUNGAL_CONFIRM:{present:true,kind:'test'}}},claims:[claim]});
 assert.equal(result.status,'abstain');
 assert.deepEqual(result.ranked,[]);
});
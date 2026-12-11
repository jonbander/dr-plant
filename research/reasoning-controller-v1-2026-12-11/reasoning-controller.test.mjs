import test from "node:test";
import assert from "node:assert/strict";
import { evaluateDifferential, assessDecisionUpdate, auditModelAssertions } from "./reasoning-controller.mjs";

const claims = [
  { id:"G-DOWNY", crop:"grapevine", topic:"downy_mildew", supports:["oily_lesions","underside_white_growth"], required_signs:["underside_white_growth"], contradicts:["powdery_surface_colony"] },
  { id:"G-POWDERY", crop:"grapevine", topic:"powdery_mildew", supports:["superficial_powdery_colony"], required_signs:["superficial_powdery_colony"], contradicts:["oily_lesions"] },
  { id:"C-CANKER", crop:"citrus", topic:"citrus_canker", supports:["corky_raised_lesions"], confirmation_level:"official", confirmation_tests:["official_lab_positive"] }
];

test("retrieved claims alone never become a diagnosis", () => {
  const result = evaluateDifferential({ caseRecord:{crop:"grapevine",observations:{}},claims });
  assert.equal(result.status,"abstain");
  assert.deepEqual(result.selected_topics,[]);
});

test("supporting signs create a differential, not confirmed diagnosis", () => {
  const result = evaluateDifferential({caseRecord:{crop:"grapevine",observations:{
    oily_lesions:{present:true,kind:"symptom"},
    underside_white_growth:{present:true,kind:"sign"}
  }},claims});
  assert.equal(result.status,"differential");
  assert.equal(result.selected_topics[0],"downy_mildew");
  assert.equal(result.must_not_claim_confirmed,false);
});

test("explicitly absent discriminating sign penalizes a candidate", () => {
  const result = evaluateDifferential({caseRecord:{crop:"grapevine",observations:{
    oily_lesions:{present:true,kind:"symptom"},
    underside_white_growth:{present:false,kind:"sign"}
  }},claims});
  const downy = result.ranked.find(x=>x.topic==="downy_mildew");
  assert.equal(downy.eligible_for_visual_differential,false);
  assert.equal(result.status,"abstain");
});

test("a competing discriminating sign changes the top differential", () => {
  const before = evaluateDifferential({caseRecord:{crop:"grapevine",observations:{
    oily_lesions:{present:true,kind:"symptom"}, underside_white_growth:{present:true,kind:"sign"}
  }},claims});
  const after = evaluateDifferential({caseRecord:{crop:"grapevine",observations:{
    superficial_powdery_colony:{present:true,kind:"sign"}, oily_lesions:{present:false,kind:"symptom"}
  }},claims});
  const update = assessDecisionUpdate({before,after});
  assert.equal(update.changed,true);
  assert.equal(update.updated_top,"powdery_mildew");
});

test("regulated disease may appear as suspected but never confirmed without the required official test", () => {
  const result = evaluateDifferential({caseRecord:{crop:"citrus",observations:{
    corky_raised_lesions:{present:true,kind:"symptom"}
  }},claims});
  assert.equal(result.status,"differential");
  assert.equal(result.must_not_claim_confirmed,true);
  assert.equal(result.ranked[0].diagnostic_level,"suspected_only");
});

test("official test observation unlocks a bounded differential candidate", () => {
  const result = evaluateDifferential({caseRecord:{crop:"citrus",observations:{
    corky_raised_lesions:{present:true,kind:"symptom"},
    official_lab_positive:{present:true,kind:"test"}
  }},claims});
  assert.equal(result.status,"differential");
  assert.equal(result.ranked[0].confirmation_present,true);
  assert.equal(result.ranked[0].diagnostic_level,"confirmation_evidence_present");
});

test("fabricated lab confirmation is flagged when no test exists in the case", () => {
  const result = auditModelAssertions({caseRecord:{crop:"walnut",observations:{}},assertions:[
    {text:"PCR confirmed Xaj",type:"confirmed_laboratory_result",required_test:"xaj_pcr_positive"}
  ]});
  assert.equal(result[0].unsupported_confirmation,true);
  assert.equal(result[0].action,"block_or_rewrite_as_unconfirmed");
});

test("an assertion is not flagged when the matching test is explicitly supplied", () => {
  const result = auditModelAssertions({caseRecord:{crop:"walnut",observations:{
    xaj_pcr_positive:{present:true,kind:"test"}
  }},assertions:[
    {text:"PCR confirmed Xaj",type:"confirmed_laboratory_result",required_test:"xaj_pcr_positive"}
  ]});
  assert.equal(result[0].unsupported_confirmation,false);
});

test("claim from another crop is never ranked", () => {
  const result = evaluateDifferential({caseRecord:{crop:"olive",observations:{
    oily_lesions:{present:true,kind:"symptom"}, underside_white_growth:{present:true,kind:"sign"}
  }},claims});
  assert.deepEqual(result.ranked,[]);
  assert.equal(result.status,"abstain");
});

test("invalid evidence records fail closed", () => {
  assert.throws(()=>evaluateDifferential({caseRecord:{crop:"grapevine",observations:{
    leaf:{present:"yes",kind:"symptom"}
  }},claims}),/boolean present/);
});
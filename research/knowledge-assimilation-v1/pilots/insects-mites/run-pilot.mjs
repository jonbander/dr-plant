import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';
import { buildSpecialistCurricula } from '../../build-specialist-curricula.mjs';

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, '../../../../');
const pilot = JSON.parse(readFileSync(resolve(here, 'pilot-cases.json'), 'utf8'));
const curriculum = buildSpecialistCurricula().curricula[pilot.specialist_id];
const model = process.env.OLLAMA_MODEL || pilot.model;
const baseUrl = process.env.OLLAMA_URL || 'http://127.0.0.1:11434';
const outputDir = resolve(here, 'results');
mkdirSync(outputDir, {recursive:true});

const system = `You are the ${curriculum.title} specialist in a multi-expert plant diagnosis system. You are NOT a general plant pathologist. Use only your specialty knowledge and crop context explicitly supplied. If the case belongs to another specialty, say OUT_OF_SPECIALTY and identify which expertise is needed. If evidence is weak, abstain or ask one high-value question. Distinguish observed case facts from reference knowledge. Never invent specimens, microscopy, laboratory results, prevalence, or certainty. Return: scope_status, ranked_differential, evidence_for, evidence_against, missing_discriminator, confirmation_limit, confidence_rationale, source_claim_ids.`;

async function chat(messages, seed=42) {
  const started = performance.now();
  const response = await fetch(`${baseUrl}/api/chat`, {method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({model,stream:false,keep_alive:'10m',messages,options:{temperature:0,seed,num_predict:500,top_p:1}})});
  if (!response.ok) throw new Error(`Ollama HTTP ${response.status}: ${await response.text()}`);
  const data = await response.json();
  return {text:data.message?.content ?? '',elapsed_ms:Math.round(performance.now()-started),prompt_eval_count:data.prompt_eval_count ?? null,eval_count:data.eval_count ?? null};
}

async function main() {
  const health = await fetch(`${baseUrl}/api/tags`).catch(()=>null);
  if (!health?.ok) throw new Error(`MODEL_RUNTIME_UNAVAILABLE: no Ollama server at ${baseUrl}; no model inference was run.`);
  const claims = curriculum.claims;
  const learningPrompt = [
    curriculum.learning_protocol,
    '',
    'SPECIALIST SOURCE MATERIAL (JSON; reference claims only, not current case evidence):',
    JSON.stringify(claims,null,2),
    '',
    'Now perform the six learning passes. Produce a compact, source-grounded learned representation matching specialist-learning-record.schema.json. Explicitly list what you do not know. Do not diagnose any patient case in this step.'
  ].join('\n');
  const baselineMessages = [];
  const teachingMessages = [{role:'system',content:system},{role:'user',content:learningPrompt}];
  const learned = await chat(teachingMessages);
  teachingMessages.push({role:'assistant',content:learned.text});

  const results=[];
  for (const c of pilot.cases) {
    const casePrompt = `CASE ${c.id}\nCrop: ${c.crop}\nObserved description: ${c.description}\nApply your specialty. Do not assume any sign that is not stated.`;
    const baseline = await chat([{role:'system',content:system},{role:'user',content:casePrompt}]);
    const withLearning = await chat([...teachingMessages,{role:'user',content:casePrompt}]);
    results.push({case_id:c.id,crop:c.crop,purpose:c.purpose,expected:c.expected,baseline,after_learning:withLearning});
    console.log(`${c.id}: baseline ${baseline.elapsed_ms}ms; learned ${withLearning.elapsed_ms}ms`);
  }
  const output={schema_version:'1.0.0',model,base_url:baseUrl,specialist_id:pilot.specialist_id,claim_ids:claims.map(c=>c.id),generation:{temperature:0,seed:42,top_p:1,num_predict:500},learning:{...learned},case_count:results.length,results,warning:'Raw responses require blinded expert adjudication; do not treat lexical match or self-explanation as proof of learning.'};
  writeFileSync(resolve(outputDir,'raw-results.json'),JSON.stringify(output,null,2)+'\n');
  console.log(`Saved ${results.length} paired cases to ${resolve(outputDir,'raw-results.json')}`);
}

main().catch(error=>{console.error(error.message);process.exitCode=2;});

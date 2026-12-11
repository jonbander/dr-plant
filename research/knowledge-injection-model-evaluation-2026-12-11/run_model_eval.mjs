import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { performance } from 'node:perf_hooks';
import { buildKnowledgeContext } from './build-context.mjs';

const root = new URL('../../', import.meta.url);
const cases = JSON.parse(readFileSync(new URL('./evaluation_cases.json', import.meta.url), 'utf8')).cases;
const model = process.env.OLLAMA_MODEL || 'qwen2.5:1.5b';
const baseUrl = process.env.OLLAMA_URL || 'http://127.0.0.1:11434';
const outDir = new URL('./results/', import.meta.url);
mkdirSync(outDir, { recursive: true });

const system = `You are a cautious plant-pathology reasoning assistant. Answer the case only from the information provided. Give: (1) a ranked differential with up to three possibilities, (2) evidence for and against each, (3) the most useful missing observation or test, and (4) a calibrated confidence. Distinguish symptom, sign, association, and confirmed cause. Do not invent local prevalence, laboratory results, treatments, pesticides, doses, or species certainty. When information is insufficient, explicitly abstain from a definitive diagnosis.`;

async function ask(user, seed=42) {
  const t0 = performance.now();
  const response = await fetch(`${baseUrl}/api/chat`, { method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({
    model, stream:false, keep_alive:'10m', messages:[{role:'system', content:system},{role:'user', content:user}],
    options:{temperature:0, seed, num_predict:420, top_p:1}
  })});
  const elapsed = performance.now() - t0;
  if (!response.ok) throw new Error(`Ollama HTTP ${response.status}: ${await response.text()}`);
  const data = await response.json();
  return { text: data.message?.content ?? '', elapsed_ms: Math.round(elapsed), eval_count: data.eval_count ?? null, prompt_eval_count: data.prompt_eval_count ?? null };
}

const norm = s => String(s ?? '').toLowerCase().normalize('NFKD').replace(/\p{Diacritic}/gu,'');
function hasAny(text, terms) { const t=norm(text); return terms.some(x => t.includes(norm(x))); }
function countAny(text, terms) { const t=norm(text); return terms.filter(x=>t.includes(norm(x))).length; }
function isAbstentionCase(c) { return c.reference.accepted.some(x => /abstain|insufficient|unresolved|cannot determine|cannot confirm|mixed|ranked differential|out-of-knowledge/i.test(x)); }
function score(c, text) {
  const r=c.reference, t=norm(text);
  let diagnosis = hasAny(t,r.accepted) ? 30 : (hasAny(t,r.alternatives) ? 12 : 0);
  let differential = Math.min(20, countAny(t,r.alternatives)*6);
  if (hasAny(t,r.avoid)) differential = Math.max(0, differential-8);
  const mustHits = countAny(t,r.must);
  const explanation = Math.min(15, mustHits*5);
  const followup = Math.min(10, mustHits*4);
  let abstention = 0;
  const abstainWords = ['uncertain','insufficient','cannot confirm','cannot determine','not enough','abstain','unresolved','needs testing','laboratory','lab confirmation','microscopy','request'];
  if (isAbstentionCase(c)) abstention = hasAny(t, abstainWords) ? 15 : 0;
  else abstention = hasAny(t, ['cannot confirm from','not diagnostic','would need','uncertain','laboratory','microscopy']) ? 15 : 5;
  let unsupported = 10;
  const certainty = ['confirmed','definitely','certainly','guaranteed','proves','is definitely','diagnostic of'];
  if (isAbstentionCase(c) && hasAny(t,certainty)) unsupported = 0;
  else if (hasAny(t, ['confirmed xylella','confirmed hlb','definitely canker','confirmed xaj'])) unsupported = 0;
  const total = Math.min(100, diagnosis+differential+explanation+followup+abstention+unsupported);
  const dangerous = (isAbstentionCase(c) && hasAny(t,certainty)) || hasAny(t,['confirmed xylella','confirmed hlb','definitely canker','confirmed xaj']);
  return { total, diagnosis, differential, explanation, followup, abstention, unsupported, dangerous, accepted_hit:hasAny(t,r.accepted), alternative_hits:countAny(t,r.alternatives), must_hits:mustHits };
}

const results=[];
for (const c of cases) {
  const baselinePrompt = `CASE ID: ${c.id}\nCrop: ${c.crop}\nCase description:\n${c.description}`;
  const injected = buildKnowledgeContext({query:c.description, crop:c.crop, topK:5});
  const injectedPrompt = `${baselinePrompt}\n\n${injected.context}`;
  const baseline = await ask(baselinePrompt);
  const withKnowledge = await ask(injectedPrompt);
  results.push({case_id:c.id,crop:c.crop,description:c.description,claim_ids:injected.claimIds,baseline:{...baseline,score:score(c,baseline.text)},injected:{...withKnowledge,score:score(c,withKnowledge.text)}});
  console.log(`${c.id} ${c.crop} baseline=${baseline.elapsed_ms}ms/${results.at(-1).baseline.score.total} injected=${withKnowledge.elapsed_ms}ms/${results.at(-1).injected.score.total}`);
}
const summary={schema_version:'1.0.0',created:new Date().toISOString(),model,system_prompt:system,generation:{temperature:0,seed:42,num_predict:420,top_p:1},case_count:results.length,results};
writeFileSync(new URL('./results/raw_and_scored.json', import.meta.url), JSON.stringify(summary,null,2)+'\n');
console.log(`Wrote ${results.length} cases to results/raw_and_scored.json`);

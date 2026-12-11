import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, resolve } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, '../../');
const pack = JSON.parse(readFileSync(resolve(root, 'knowledge/plant-pathology/knowledge-pack-v1.json'), 'utf8'));

const SPECIALISTS = {
  fungal_oomycete: { title: 'Fungal and oomycete pathology', scope: 'Fungal and oomycete diseases, their signs, life-cycle clues, differentials and confirmation limits.', include: [/downy_mildew|powdery_mildew|trunk_disease|black_rot|excoriose|anthracnose|botrytis|canker|scab|greasy_spot|melanose|alternaria|phytophthora|peacock_spot|cercosporiosis|verticillium_wilt/i] },
  insects_mites: { title: 'Insects and mites', scope: 'Insect and mite injury patterns, pest signs, host context and specimen-level identification boundaries.', include: [/mite|thrips|leafminer|aphid/i] },
  bacterial_viral: { title: 'Bacterial and viral pathology', scope: 'Bacterial and viral syndromes, differential boundaries and laboratory or official confirmation requirements.', include: [/bacterial_blight|huanglongbing|xylella/i] },
  nutrition_abiotic: { title: 'Nutrition and abiotic stress', scope: 'Nutrient disorders, frost, heat, water, salinity, senescence and other non-infectious mimics.', include: [/nutrient|abiotic|frost|senescence/i] },
  diagnostic_safety: { title: 'Diagnostic safety and evidence standards', scope: 'Open-set recognition, mixed causes, evidence classes, uncertainty, abstention and confirmation boundaries.', include: [/abstention|open.?set/i] }
};

function classify(claim) {
  if (claim.crop === 'cross_crop') return ['diagnostic_safety'];
  const hits = Object.entries(SPECIALISTS).filter(([key, spec]) => key !== 'crop_context' && spec.include.some(rx => rx.test(claim.topic) || rx.test(claim.id)) ).map(([key]) => key);
  return hits.length ? hits : ['diagnostic_safety'];
}

function learningProtocol(specialist, claims) {
  return [
    'You are a specialist learner, not a diagnosis generator. The source records below are reference material, not observations from a patient case.',
    `SPECIALTY: ${specialist.title}`,
    `SCOPE: ${specialist.scope}`,
    'LEARNING TASK — complete all passes in order:',
    '1. EXTRACT: rewrite each claim as compact concepts: host/crop, causal group, affected organs, symptoms, signs, epidemiology/context, evidence class, source and limits. Keep unknown fields unknown.',
    '2. RELATE: build explicit relations between concepts (causes, resembles, differs_from, requires_context, requires_test, occurs_on, may_coexist). Every relation must cite source claim IDs; do not infer unsupported causality.',
    '3. CONTRAST: compare each claim with its listed differentials. State the discriminating observation and what would weaken each candidate. If the source does not provide a discriminator, mark it unresolved rather than inventing one.',
    '4. APPLY: solve fresh synthetic cases using only observed case facts. Never convert a retrieved reference statement into a case observation. Show supporting, missing and contradictory evidence separately.',
    '5. SELF-TEST: create at least two counterfactual pairs where changing one observation changes or does not change the differential for a justified reason. Include an abstention case.',
    '6. CONSOLIDATE: produce a concise specialist memory with concepts, relationships, contrast rules, unresolved questions and source IDs. Deduplicate equivalent facts; preserve conflicting sources as conflicts, not averaged truths.',
    'OUTPUT RULES: return structured JSON matching specialist-learning-record.schema.json. No invented citations, tests, local prevalence, treatment advice or certainty. This is a proposed learned representation and must pass validation and held-out evaluation before reuse.',
    `SOURCE CLAIM IDS: ${claims.map(c => c.id).join(', ')}`
  ].join('\n');
}

export function buildSpecialistCurricula({ knowledgePack = pack } = {}) {
  if (!Array.isArray(knowledgePack.claims)) throw new TypeError('knowledgePack.claims must be an array');
  const curricula = Object.fromEntries(Object.entries(SPECIALISTS).map(([key, specialist]) => [key, {
    specialist_id: key,
    title: specialist.title,
    scope: specialist.scope,
    claims: knowledgePack.claims.filter(claim => classify(claim).includes(key)).map(claim => ({
      id: claim.id, crop: claim.crop, topic: claim.topic, statement: claim.statement,
      evidence_class: claim.evidence_class, confidence: claim.confidence,
      differential: claim.differential ?? [], follow_up: claim.follow_up ?? [],
      limits: claim.limits ?? [], sources: claim.sources ?? [], retrieval_terms: claim.retrieval_terms ?? []
    })),
  } ]));
  for (const [key, item] of Object.entries(curricula)) item.learning_protocol = learningProtocol(SPECIALISTS[key], item.claims);
  return { schema_version: '1.0.0', status: 'research_only_curriculum_not_model_learning', source: 'knowledge/plant-pathology/knowledge-pack-v1.json', specialist_count: Object.keys(curricula).length, shared_crop_context: { crops: ['grapevine','citrus','olive','walnut'], dimensions: ['phenology','plant_organ','leaf_age','cultivar_when_known','season','weather_history','irrigation_and_soil_context','canopy_distribution','orchard_or_vineyard_pattern'], policy: 'Attach only relevant observed context to each specialist; this layer is shared metadata, not a disease-specialist curriculum.' }, curricula };
}

export function validateLearningRecord(record, curriculum) {
  const errors = [];
  if (!record || record.specialist_id !== curriculum.specialist_id) errors.push('specialist_id_mismatch');
  const allowed = new Set(curriculum.claims.map(c => c.id));
  const cited = new Set(record?.source_claim_ids ?? []);
  for (const id of cited) if (!allowed.has(id)) errors.push(`out_of_scope_source:${id}`);
  for (const section of ['concepts', 'relations', 'contrast_rules', 'unresolved_questions']) if (!Array.isArray(record?.[section])) errors.push(`missing_array:${section}`);
  for (const relation of record?.relations ?? []) if (!['causes','resembles','differs_from','requires_context','requires_test','occurs_on','may_coexist'].includes(relation.type)) errors.push(`invalid_relation:${relation.type}`);
  for (const item of [...(record?.concepts ?? []), ...(record?.relations ?? []), ...(record?.contrast_rules ?? [])]) {
    const refs = item.source_claim_ids ?? [];
    if (!refs.length) errors.push('unsupported_item_without_source');
    for (const id of refs) if (!allowed.has(id)) errors.push(`unsupported_reference:${id}`);
  }
  return { valid: errors.length === 0, errors };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const output = buildSpecialistCurricula();
  const target = resolve(here, 'specialist-curricula-v1.json');
  writeFileSync(target, JSON.stringify(output, null, 2) + '\n');
  process.stdout.write(JSON.stringify({ output: target, specialist_count: output.specialist_count, counts: Object.fromEntries(Object.entries(output.curricula).map(([k,v]) => [k,v.claims.length])) }, null, 2) + '\n');
}

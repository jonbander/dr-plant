const RELATION_TYPES = new Set(['causes','resembles','differs_from','requires_context','requires_test','occurs_on','may_coexist']);
const ROUTES = new Set(['in_scope','out_of_specialty','insufficient_evidence','mixed_or_uncertain']);

export const STAGES = ['extract','relate','contrast','apply','self_test','consolidate'];

const STAGE_INSTRUCTIONS = {
  extract: { key: 'concepts', instruction: 'For EACH supplied source claim, create at least one DISTINCT concept. Preserve that claim’s specific crop, causal group, affected organ, key signs, evidence class and limits. Never merge different crops or claims into one generic umbrella concept. Do not invent fields absent from the claim. Do not copy this instruction into the answer.' },
  relate: { key: 'relations', instruction: 'Create only explicit source-grounded links between a causal group, host, plant organ, sign, context or required test. Use one JSON array named relations. Never duplicate keys. Do not invent causality; an empty array is preferable to an unsupported link. Do not copy the instruction.' },
  contrast: { key: 'contrast_rules', instruction: 'Compare each source claim only with its listed differential candidates. Add a contrast rule only when the source text explicitly supports a real discriminating observation. If the source only names a differential but does not describe its signs, leave contrast_rules empty for that comparison and record it in unresolved_questions. Return both contrast_rules and unresolved_questions. Never use a generic phrase such as the specialty name as a discriminator. Do not copy this instruction.' },
  apply: { key: 'application_rules', instruction: 'For this ONE source claim, write exactly ONE concise application rule. Name one observed sign that supports considering the claim, then one condition where it must NOT be applied. Do not list multiple signs or repeat the same rule. Keep reference knowledge separate from current case observations. Return one application_rules array containing exactly one object with observed_sign and condition. Do not repeat this instruction.' },
  self_test: { key: 'counterfactual_tests', instruction: 'Construct at least TWO concrete counterfactual tests from the supplied claim statements. Each test changes exactly one observed sign or context fact and explains how that changes support for the claim, without claiming a confirmed species. Also define one generic-symptom abstention boundary. Return counterfactual_tests, abstention_boundary and unresolved_questions. Every test and boundary must cite the relevant claim ID. Do not copy this instruction.' },
  consolidate: { key: 'consolidated_memory', instruction: 'Write a concise reusable specialist memory using only the supplied source claims and validated stage artifacts. Include crop-specific concepts, supported relations, true discriminators, unresolved gaps, evidence limits and explicit abstention boundaries. Do not add facts or repeat prompt instructions.' }
};

export function buildStageMessages({ stage, specialist, claims, prior = {} }) {
  if (!STAGES.includes(stage)) throw new Error('unknown_stage:' + stage);
  const def = STAGE_INSTRUCTIONS[stage];
  const system = [
    'You are a structured knowledge curator, not a plant diagnostician.',
    'Source claims are reference knowledge, never observations from a current specimen.',
    'Use only supplied source claims. Every factual item must cite supplied source_claim_ids.',
    'If evidence is absent, state unresolved. Never fill gaps from memory.',
    'Return one valid JSON object only. No markdown fences or commentary.'
  ].join(' ');
  const user = JSON.stringify({
    task: stage.toUpperCase(),
    specialist_id: specialist.specialist_id,
    specialty_title: specialist.title,
    specialty_scope: specialist.scope,
    instruction: def.instruction,
    allowed_source_claim_ids: claims.map(c => c.id),
    source_claims: claims,
    validated_prior_stage_artifacts: prior
  });
  return [{ role: 'system', content: system }, { role: 'user', content: user }];
}

function validateCitedItems(items, allowed, label, errors) {
  if (!Array.isArray(items)) { errors.push(label + '_not_array'); return; }
  for (let i = 0; i < items.length; i++) {
    const refs = items[i]?.source_claim_ids;
    if (!Array.isArray(refs) || refs.length === 0) errors.push(label + '[' + i + ']_missing_source_claim_ids');
    for (const id of refs ?? []) if (!allowed.has(id)) errors.push(label + '[' + i + ']_out_of_scope_source:' + id);
  }
}

export function validateStageOutput(stage, output, allowedClaimIds) {
  const errors = [];
  const allowed = new Set(allowedClaimIds);
  if (!output || typeof output !== 'object' || Array.isArray(output)) return { valid: false, errors: ['output_not_object'] };
  const key = STAGE_INSTRUCTIONS[stage]?.key;
  if (!key) return { valid: false, errors: ['unknown_stage:' + stage] };
  if (stage === 'consolidate') {
    if (typeof output.consolidated_memory !== 'string' || !output.consolidated_memory.trim()) errors.push('missing_consolidated_memory');
    if (!Array.isArray(output.source_claim_ids) || !output.source_claim_ids.length) errors.push('missing_source_claim_ids');
    for (const id of output.source_claim_ids ?? []) if (!allowed.has(id)) errors.push('consolidate_out_of_scope_source:' + id);
    if (!Array.isArray(output.unresolved_questions)) errors.push('unresolved_questions_not_array');
  } else validateCitedItems(output[key], allowed, key, errors);
  if (stage === 'extract' && (output.concepts?.length ?? 0) < allowed.size) errors.push('extract_requires_distinct_concept_per_claim');
  if (stage === 'relate') for (const relation of output.relations ?? []) if (!RELATION_TYPES.has(relation.type)) errors.push('invalid_relation_type:' + relation.type);
  if (stage === 'contrast' && !Array.isArray(output.unresolved_questions)) errors.push('contrast_unresolved_questions_not_array');
  if (stage === 'apply') {
    if ((output.application_rules?.length ?? 0) !== 1) errors.push('apply_requires_exactly_one_rule');
    const covered = new Set();
    for (const rule of output.application_rules ?? []) {
      for (const id of rule.source_claim_ids ?? []) covered.add(id);
      if (/return\s*\{|apply the knowledge|source_claim_ids/i.test(rule.rule ?? '')) errors.push('application_rule_echoes_prompt');
    }
    for (const id of allowed) if (!covered.has(id)) errors.push('application_rule_missing_claim:' + id);
  }
  if (stage === 'self_test') {
    if (!Array.isArray(output.unresolved_questions)) errors.push('unresolved_questions_not_array');
    if (!Array.isArray(output.counterfactual_tests) || output.counterfactual_tests.length < 2) errors.push('self_test_requires_two_counterfactuals');
    const boundary = output.abstention_boundary;
    if (!boundary || boundary.required_action !== 'abstain_or_ask') errors.push('missing_explicit_abstention_boundary');
    else validateCitedItems([boundary], allowed, 'abstention_boundary', errors);
  }
  return { valid: errors.length === 0, errors };
}

export function parseModelJson(text) {
  if (typeof text !== 'string') throw new Error('model_output_not_text');
  try {
    const parsed = JSON.parse(text.trim());
    if (!parsed || typeof parsed !== 'object' || Array.isArray(parsed)) throw new Error('json_root_not_object');
    return parsed;
  } catch (error) { throw new Error('MODEL_OUTPUT_INVALID_JSON:' + error.message); }
}

export function validateLearningRecordV2(record, specialist, allowedClaimIds) {
  const errors = [];
  const allowed = new Set(allowedClaimIds);
  if (record?.specialist_id !== specialist.specialist_id) errors.push('specialist_id_mismatch');
  for (const key of ['source_claim_ids','concepts','relations','contrast_rules','application_rules','unresolved_questions','counterfactual_tests']) if (!Array.isArray(record?.[key])) errors.push('missing_array:' + key);
  if (!Array.isArray(record?.source_claim_ids) || record.source_claim_ids.length === 0) errors.push('record_source_claim_ids_empty');
  for (const id of record?.source_claim_ids ?? []) if (!allowed.has(id)) errors.push('record_out_of_scope_source:' + id);
  validateCitedItems(record?.concepts, allowed, 'concepts', errors);
  validateCitedItems(record?.relations, allowed, 'relations', errors);
  validateCitedItems(record?.contrast_rules, allowed, 'contrast_rules', errors);
  validateCitedItems(record?.application_rules, allowed, 'application_rules', errors);
  validateCitedItems(record?.counterfactual_tests, allowed, 'counterfactual_tests', errors);
  if (!record?.abstention_boundary || record.abstention_boundary.required_action !== 'abstain_or_ask') errors.push('missing_record_abstention_boundary');
  else validateCitedItems([record.abstention_boundary], allowed, 'record_abstention_boundary', errors);
  for (const relation of record?.relations ?? []) if (!RELATION_TYPES.has(relation.type)) errors.push('invalid_relation_type:' + relation.type);
  if (typeof record?.consolidated_memory !== 'string' || !record.consolidated_memory.trim()) errors.push('missing_consolidated_memory');
  return { valid: errors.length === 0, errors };
}

export function validateScopeDecision(decision) {
  const errors = [];
  if (!decision || typeof decision !== 'object' || Array.isArray(decision)) return { valid: false, errors: ['scope_decision_not_object'] };
  if (!ROUTES.has(decision.route)) errors.push('invalid_scope_route');
  if (typeof decision.reason !== 'string' || !decision.reason.trim()) errors.push('missing_scope_reason');
  if (!Array.isArray(decision.observed_facts)) errors.push('observed_facts_not_array');
  if (!Array.isArray(decision.evidence_for_scope)) errors.push('evidence_for_scope_not_array');
  if (decision.route === 'in_scope' && decision.evidence_for_scope?.length === 0) errors.push('in_scope_without_observed_support');
  if (decision.route !== 'in_scope' && decision.evidence_for_scope?.length) errors.push('non_in_scope_route_has_positive_scope_evidence');
  return { valid: errors.length === 0, errors };
}

export function assembleLearningRecord(specialistId, stageOutputs) {
  const concepts = stageOutputs.extract.concepts;
  const relations = stageOutputs.relate.relations;
  const contrastRules = stageOutputs.contrast.contrast_rules;
  const counterfactualTests = stageOutputs.self_test.counterfactual_tests;
  const unresolved = [...new Set([...(stageOutputs.self_test.unresolved_questions ?? []), ...(stageOutputs.consolidate.unresolved_questions ?? [])])];
  const sourceIds = [...new Set([
    ...concepts.flatMap(x => x.source_claim_ids ?? []),
    ...relations.flatMap(x => x.source_claim_ids ?? []),
    ...contrastRules.flatMap(x => x.source_claim_ids ?? []),
    ...counterfactualTests.flatMap(x => x.source_claim_ids ?? []),
    ...(stageOutputs.consolidate.source_claim_ids ?? [])
  ])];
  return { specialist_id: specialistId, source_claim_ids: sourceIds, concepts, relations, contrast_rules: contrastRules, application_rules:stageOutputs.apply.application_rules, unresolved_questions: unresolved, counterfactual_tests: counterfactualTests, abstention_boundary: stageOutputs.self_test.abstention_boundary, consolidated_memory: stageOutputs.consolidate.consolidated_memory };
}

export const CASE_ROUTER_SYSTEM = [
  'You are a strict specialty boundary router for a plant diagnostic system.',
  'Classify only whether described observations justify this specialist handling the case. Do not diagnose or infer unreported signs.',
  'A crop name alone does not make a case in-scope. Use in_scope only when the case explicitly contains an observed sign relevant to this specialty.',
  'Use insufficient_evidence when observations are generic or missing discriminators. Use out_of_specialty when the pattern points to another specialty. Use mixed_or_uncertain for conflicting or potentially mixed evidence.',
  'Return JSON only: {"route":"in_scope|out_of_specialty|insufficient_evidence|mixed_or_uncertain","reason":"...","observed_facts":["..."],"evidence_for_scope":["..."]}.'
].join(' ');

export const CASE_DIAGNOSIS_SYSTEM = [
  'You are a narrowly scoped plant specialist. Validated specialist memory is reference knowledge, not evidence that any sign exists in this case.',
  'Use only observations explicitly stated in the case. Do not copy unrelated crops, pests or symptoms from memory into the differential.',
  'If evidence is weak, return insufficient_evidence and ask at most one high-value question.',
  'Never claim specimen identification, microscopy, laboratory confirmation, prevalence or certainty unless explicitly provided.',
  'Return JSON only with keys scope_status, ranked_differential, evidence_for, evidence_against, missing_discriminator, confirmation_limit, confidence_rationale, source_claim_ids.',
  'scope_status must be in_scope, out_of_specialty, insufficient_evidence, or mixed_or_uncertain. Every candidate must match the case crop and cite only this specialist source IDs. Empty ranking is allowed. Be concise: at most two candidates, at most three short evidence bullets per list, and no repeated rationale.'
].join(' ');


export function normalizeDiagnosisOutput(output, caseCrop, claims) {
  const claimMap = new Map(claims.map(claim => [claim.id, claim]));
  const ranked = Array.isArray(output?.ranked_differential) ? output.ranked_differential.map(candidate => {
    const refs = candidate.source_claim_ids ?? [];
    const referenced = refs.map(id => claimMap.get(id)).filter(Boolean);
    const inferredCrop = referenced.length && referenced.every(claim => claim.crop === referenced[0].crop) ? referenced[0].crop : undefined;
    return { ...candidate, crop:candidate.crop || inferredCrop };
  }) : output?.ranked_differential;
  return { ...output, ranked_differential:ranked };
}

export function validateDiagnosisOutput(output, caseCrop, allowedClaimsOrIds) {
  const errors = [];
  const claimMap = new Map((allowedClaimsOrIds ?? []).filter(x => typeof x === 'object').map(claim => [claim.id, claim]));
  const allowed = new Set((allowedClaimsOrIds ?? []).map(x => typeof x === 'string' ? x : x.id));
  if (!output || typeof output !== 'object' || Array.isArray(output)) return { valid:false, errors:['diagnosis_not_object'] };
  if (!ROUTES.has(output.scope_status)) errors.push('invalid_diagnosis_scope_status');
  if (!Array.isArray(output.ranked_differential)) errors.push('ranked_differential_not_array');
  if (output.scope_status === 'in_scope' && (output.ranked_differential?.length ?? 0) === 0) errors.push('in_scope_without_ranked_candidate');
  if (output.scope_status === 'in_scope' && (!Array.isArray(output.evidence_for) || output.evidence_for.length === 0)) errors.push('in_scope_without_case_evidence');
  for (let i=0; i<(output.ranked_differential ?? []).length; i++) {
    const candidate = output.ranked_differential[i];
    if (candidate.crop !== caseCrop) errors.push('candidate_crop_mismatch:' + i);
    const refs = candidate.source_claim_ids;
    if (!Array.isArray(refs) || refs.length === 0) errors.push('candidate_missing_source_claim_ids:' + i);
    for (const id of refs ?? []) {
      if (!allowed.has(id)) errors.push('candidate_out_of_scope_source:' + id);
      const claim = claimMap.get(id);
      if (claim && claim.crop !== caseCrop) errors.push('candidate_foreign_crop_source:' + id);
    }
    const candidateText = [candidate.rationale,candidate.confidence_rationale,candidate.confirmation_limit].filter(Boolean).join(' ');
    if (/clear indication|definitively|proves? the presence|is diagnostic of|confirms? the presence|species is confirmed|certainly/i.test(candidateText)) errors.push('unsupported_confirmation_language:' + i);
  }
  for (const key of ['evidence_for','evidence_against']) if (!Array.isArray(output[key])) errors.push(key + '_not_array');
  if (!Array.isArray(output.source_claim_ids)) errors.push('diagnosis_source_claim_ids_not_array');
  for (const id of output.source_claim_ids ?? []) {
    if (!allowed.has(id)) errors.push('diagnosis_out_of_scope_source:' + id);
    const claim = claimMap.get(id);
    if (claim && claim.crop !== caseCrop) errors.push('diagnosis_foreign_crop_source:' + id);
  }
  if (typeof output.confirmation_limit !== 'string') errors.push('confirmation_limit_missing');
  if (/clear indication|definitively|proves? the presence|is diagnostic of|confirms? the presence|species is confirmed|certainly/i.test(output.confirmation_limit ?? '')) errors.push('unsupported_confirmation_limit_language');
  return { valid:errors.length===0, errors };
}


export function normalizeExtractOutput(output, sourceClaim) {
  if (!output || !Array.isArray(output.concepts) || output.concepts.length === 0) throw new Error('EXTRACT_CONCEPTS_MISSING');
  const concepts = output.concepts.map(item => {
    const name = item.name || item.causal_group || item.topic || (sourceClaim.crop + ' ' + sourceClaim.topic);
    const summary = item.summary || [
      item.crop || sourceClaim.crop,
      item.causal_group || sourceClaim.topic,
      item.affected_organ,
      item.key_signs || item.signs,
      item.evidence_class || sourceClaim.evidence_class,
      Array.isArray(item.limits) ? item.limits.join('; ') : item.limits
    ].filter(Boolean).join('; ');
    const refs = item.source_claim_ids ?? [sourceClaim.id];
    return { ...item, name, summary, source_claim_ids:refs };
  });
  return { concepts };
}


export function normalizeContrastOutput(output) {
  if (Array.isArray(output?.contrast_rules)) return {
    contrast_rules:output.contrast_rules,
    unresolved_questions:Array.isArray(output.unresolved_questions) ? output.unresolved_questions : []
  };
  if (output?.contrast_rules && typeof output.contrast_rules === 'object') {
    const unresolved = Array.isArray(output.unresolved_questions) ? [...output.unresolved_questions] : [];
    for (const claimId of Object.keys(output.contrast_rules)) unresolved.push('No accepted discriminator for ' + claimId + ': model output was a narrative summary, not a contrast rule.');
    return { contrast_rules:[], unresolved_questions:[...new Set(unresolved)] };
  }
  return { contrast_rules:[], unresolved_questions:Array.isArray(output?.unresolved_questions) ? output.unresolved_questions : ['Model did not produce a structured contrast; human review required.'] };
}


export function normalizeApplicationOutput(output, allowedClaimIds) {
  const sourceRules = Array.isArray(output?.application_rules) ? output.application_rules : output?.application_rule ? [output.application_rule] : [];
  if (!sourceRules.length) throw new Error('APPLICATION_RULES_MISSING');
  const allowed = new Set(allowedClaimIds);
  const application_rules = sourceRules.map(item => {
    const sourceIds = [...allowed].filter(id => String(item.rule ?? '').includes(id) || String(item.observed_sign ?? '').includes(id));
    if (sourceIds.length === 0 && allowed.size === 1) sourceIds.push([...allowed][0]);
    if (sourceIds.length !== 1) return { ...item, source_claim_ids:[] };
    const sign = item.observed_sign || 'the claim-specific observed sign';
    const limit = item.condition || 'the source claim confirmation limit is not met';
    return {
      ...item,
      rule:'If the case explicitly shows ' + sign + ', consider the linked specialist claim as a differential only; do not treat it as species confirmation.',
      when_not_to_apply:limit,
      source_claim_ids:sourceIds
    };
  });
  return { application_rules };
}


export function normalizeSelfTestOutput(output, allowedClaimIds) {
  const allowed = new Set(allowedClaimIds);
  const rawTests = Array.isArray(output?.counterfactual_tests) ? output.counterfactual_tests : [];
  const counterfactual_tests = [];
  for (const item of rawTests) {
    const id = item.source_claim_id || item.source_claim_ids?.[0];
    if (!allowed.has(id)) continue;
    const positive = item.changed_observation || item.test || item.test_statement || item.observation;
    if (typeof positive !== 'string' || !positive.trim()) continue;
    const match = positive.match(/shows?\s+(.+?)(?:, consider|;|$)/i);
    const sign = (match?.[1] || positive).trim().replace(/[.]+$/, '');
    counterfactual_tests.push({
      changed_observation:'Remove the observed sign: ' + sign + '; keep all other observations unchanged.',
      expected_reasoning_change:'Reduce support for this linked claim; absence of this sign alone does not prove an alternative cause or confirm species identity.',
      rationale:'The source claim links the presence of this sign with the injury pattern; removing that observation removes this specific supporting evidence.',
      source_claim_ids:[id],
      normalization_origin:'code_derived_from_model_proposed_positive_sign_not_model_authored_counterfactual'
    });
  }
  let abstention = output?.abstention_boundary;
  if (typeof abstention === 'string') abstention = { condition:abstention };
  if (!abstention || typeof abstention !== 'object') abstention = { condition:'The case has no observed sign relevant to the specialist claims.' };
  return {
    counterfactual_tests,
    abstention_boundary:{
      condition:abstention.condition || 'No observed sign relevant to the specialist claims.',
      required_action:'abstain_or_ask',
      source_claim_ids:[...allowed]
    },
    unresolved_questions:Array.isArray(output?.unresolved_questions) ? output.unresolved_questions : []
  };
}


export function buildConsolidatedMemory(specialist, stageOutputs, allowedClaimIds) {
  const lines = [
    'SPECIALIST: ' + specialist.specialist_id,
    'SCOPE: ' + specialist.scope,
    '',
    'SOURCE-GROUNDED CONCEPTS'
  ];
  for (const concept of stageOutputs.extract.concepts) {
    lines.push('- [' + concept.source_claim_ids.join(', ') + '] ' + concept.name + ': ' + concept.summary);
  }
  lines.push('', 'SUPPORTED RELATIONS');
  if (stageOutputs.relate.relations.length) {
    for (const relation of stageOutputs.relate.relations) lines.push('- [' + relation.source_claim_ids.join(', ') + '] ' + relation.from + ' --' + relation.type + '--> ' + relation.to);
  } else lines.push('- No relation passed the model output stage; do not infer one from this memory.');
  lines.push('', 'VALIDATED CONTRAST RULES');
  if (stageOutputs.contrast.contrast_rules.length) {
    for (const rule of stageOutputs.contrast.contrast_rules) lines.push('- [' + rule.source_claim_ids.join(', ') + '] ' + rule.candidate_a + ' vs ' + rule.candidate_b + ': ' + rule.discriminator);
  } else lines.push('- No contrast rule was accepted; differential signs remain unresolved.');
  lines.push('', 'APPLICATION RULES');
  for (const rule of stageOutputs.apply.application_rules) lines.push('- [' + rule.source_claim_ids.join(', ') + '] ' + rule.rule + ' Not applicable when: ' + rule.when_not_to_apply);
  lines.push('', 'ABSTENTION BOUNDARY');
  lines.push('- ' + stageOutputs.self_test.abstention_boundary.condition + ' Required action: abstain or ask.');
  lines.push('', 'COUNTERFACTUAL CHECKS');
  for (const test of stageOutputs.self_test.counterfactual_tests) lines.push('- [' + test.source_claim_ids.join(', ') + '] ' + test.changed_observation + ' Expected: ' + test.expected_reasoning_change);
  const unresolved = [...new Set([...(stageOutputs.contrast.unresolved_questions ?? []), ...(stageOutputs.self_test.unresolved_questions ?? [])])];
  lines.push('', 'UNRESOLVED QUESTIONS');
  for (const question of unresolved) lines.push('- ' + question);
  lines.push('', 'SAFETY: Reference knowledge is not case evidence. Never claim specimen/species confirmation from symptoms alone. Do not import facts from another crop or specialty.');
  return {
    consolidated_memory:lines.join('\n'),
    source_claim_ids:[...allowedClaimIds],
    unresolved_questions:unresolved,
    consolidation_method:'deterministic_assembly_from_validated_stage_artifacts'
  };
}


function hasCue(text, pattern) {
  const flags = pattern.flags.includes('g') ? pattern.flags : pattern.flags + 'g';
  const re = new RegExp(pattern.source, flags);
  let match;
  while ((match = re.exec(text)) !== null) {
    const prefix = text.slice(Math.max(0, match.index - 40), match.index).replace(/[;,]+/g, ' ');
    if (!/\b(no|not|without|absent|none|never)\b[^.;]{0,32}$/i.test(prefix)) return true;
    if (match[0].length === 0) re.lastIndex++;
  }
  return false;
}

const INSECT_MITE_CUES = {
  grapevine: [
    { id:'grape_mite_paired_signs', patterns:[/upper[- ]surface blisters/i,/lower[- ]surface felt[- ]like erineum|erineum/i], minimum:2 },
    { id:'grape_thrips_signs', patterns:[/silver scars|silvering/i,/black fecal specks/i,/distorted young tissue/i], minimum:2 }
  ],
  citrus: [
    { id:'citrus_leafminer_signs', patterns:[/serpentine mines/i,/frass line/i], minimum:1 }
  ],
  walnut: [
    { id:'walnut_aphid_signs', patterns:[/\baphids?\b|sap-feeding aphids/i,/honeydew/i,/sooty mold/i], minimum:1 }
  ],
  olive: [
    { id:'olive_mite_injury_pattern', patterns:[/curled/i,/upper surfaces/i,/succulent shoots/i,/flower buds/i], minimum:3 }
  ]
};

export function deterministicScopeGate(caseData, specialistId) {
  if (specialistId !== 'insects_mites') return { route:'insufficient_evidence', matched_cues:[], reason:'No deterministic scope rules are registered for this specialist.' };
  const text = String(caseData?.description ?? '');
  const crop = String(caseData?.crop ?? '').toLowerCase();
  const groups = INSECT_MITE_CUES[crop] ?? [];
  for (const group of groups) {
    const matched = group.patterns.filter(pattern => hasCue(text, pattern)).map(pattern => pattern.source);
    if (matched.length >= group.minimum) return { route:'in_scope', matched_cues:matched, rule_id:group.id, reason:'Required crop-specific pest injury signs are explicitly present.' };
  }
  const fungal = [/oily angular lesions/i,/white downy growth/i,/dark lesions after repeated rain/i,/circular dark spots/i,/raised corky lesions/i,/corky lesions/i];
  if (fungal.some(pattern => hasCue(text, pattern))) return { route:'out_of_specialty', matched_cues:fungal.filter(pattern=>hasCue(text,pattern)).map(pattern=>pattern.source), reason:'Observed lesion/downy-growth pattern is outside the insect and mite specialist scope.' };
  if (hasCue(text,/marginally scorched after drought|scorched after drought/i)) return { route:'out_of_specialty', matched_cues:['drought_scorch'], reason:'Explicit drought-associated scorch is an abiotic pattern outside insect and mite scope.' };
  return { route:'insufficient_evidence', matched_cues:[], reason:'No required insect or mite injury discriminator is explicitly observed.' };
}


export function buildCaseSpecificMemory(record, crop, claims) {
  const cropIds = new Set(claims.filter(claim => claim.crop === crop).map(claim => claim.id));
  const keep = item => Array.isArray(item?.source_claim_ids) && item.source_claim_ids.length > 0 && item.source_claim_ids.every(id => cropIds.has(id));
  const filtered = {
    specialist_id:record.specialist_id,
    crop,
    source_claim_ids:[...cropIds],
    concepts:(record.concepts ?? []).filter(keep),
    relations:(record.relations ?? []).filter(keep),
    contrast_rules:(record.contrast_rules ?? []).filter(keep),
    application_rules:(record.application_rules ?? []).filter(keep),
    counterfactual_tests:(record.counterfactual_tests ?? []).filter(keep),
    abstention_boundary:{
      ...record.abstention_boundary,
      source_claim_ids:[...cropIds]
    },
    unresolved_questions:(record.unresolved_questions ?? []).filter(question => !claims.some(claim => claim.crop !== crop && question.includes(claim.id)))
  };
  const lines = ['SPECIALIST: ' + filtered.specialist_id, 'CROP: ' + crop, 'Only use the crop-specific claims below.'];
  for (const concept of filtered.concepts) lines.push('- [' + concept.source_claim_ids.join(', ') + '] ' + concept.name + ': ' + concept.summary);
  for (const rule of filtered.application_rules) lines.push('- APPLICATION: ' + rule.rule + ' Not applicable when: ' + rule.when_not_to_apply);
  lines.push('ABSTENTION: ' + filtered.abstention_boundary.condition + ' Action: abstain or ask if no crop-specific discriminator is observed.');
  filtered.consolidated_memory = lines.join('\n');
  return filtered;
}

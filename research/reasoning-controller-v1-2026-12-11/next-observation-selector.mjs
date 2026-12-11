/** Research-only deterministic selector for the next useful field observation. */
const specificityWeight = { high: 3, moderate: 2, low: 1 };

export function selectNextObservation({ caseRecord, claims, features, result, includeTests = false }) {
  if (!caseRecord?.crop || !caseRecord?.observations || !Array.isArray(claims) || !Array.isArray(features)) {
    throw new TypeError('caseRecord, claims and features are required');
  }
  const observed = new Set(Object.keys(caseRecord.observations));
  const inScope = claims.filter(c => c.enabled_for_ranking !== false && (c.crop === caseRecord.crop || c.crop === 'cross_crop'));
  const rankedIds = result?.ranked?.map(x => x.claim_id) ?? [];
  const rankedClaims = rankedIds.map(id => inScope.find(c => c.id === id)).filter(Boolean);
  const candidates = rankedClaims.length ? rankedClaims : inScope;
  const top = candidates[0];
  const runnerUp = candidates[1];
  const pool = features.filter(f => f.crop === caseRecord.crop && !observed.has(f.id) && (includeTests || f.kind !== 'test'));

  const scored = pool.map(feature => {
    const topRelevant = Boolean(top && ([...(top.supports ?? []), ...(top.required_signs ?? [])].includes(feature.id)));
    const runnerRelevant = Boolean(runnerUp && ([...(runnerUp.supports ?? []), ...(runnerUp.required_signs ?? [])].includes(feature.id)));
    const topContradiction = Boolean(top && (top.contradicts ?? []).includes(feature.id));
    const runnerContradiction = Boolean(runnerUp && (runnerUp.contradicts ?? []).includes(feature.id));
    const discriminates = (topRelevant && runnerContradiction) || (runnerRelevant && topContradiction);
    const claimCoverage = candidates.filter(c => (c.supports ?? []).includes(feature.id) || (c.required_signs ?? []).includes(feature.id) || (c.contradicts ?? []).includes(feature.id)).length;
    const specificity = specificityWeight[feature.specificity] ?? 1;
    const score = specificity * 2 + (topRelevant ? 5 : 0) + (discriminates ? 8 : 0) + (claimCoverage > 1 ? 2 : 0) - (feature.kind === 'context' ? 1 : 0);
    return { feature_id: feature.id, description: feature.description, kind: feature.kind, specificity: feature.specificity, score, discriminates_between_top_candidates: discriminates, related_claims: candidates.filter(c => (c.supports ?? []).includes(feature.id) || (c.required_signs ?? []).includes(feature.id) || (c.contradicts ?? []).includes(feature.id)).map(c => c.id) };
  }).sort((a,b) => b.score-a.score || a.feature_id.localeCompare(b.feature_id));

  const best = scored[0] ?? null;
  return {
    status: best ? 'ask_observation' : 'no_unobserved_discriminator',
    feature_id: best?.feature_id ?? null,
    question: best ? `Can you check whether this is present: ${best.description}` : null,
    rationale: best ? (best.discriminates_between_top_candidates ? 'This observation can separate the leading differentials.' : 'This is the strongest currently unmapped observation linked to the in-scope differentials.') : 'No eligible unobserved feature remains; abstain or request expert/laboratory assessment as appropriate.',
    alternatives: scored.slice(1,4),
    excluded_test_features: includeTests ? [] : features.filter(f => f.crop === caseRecord.crop && !observed.has(f.id) && f.kind === 'test').map(f => f.id)
  };
}

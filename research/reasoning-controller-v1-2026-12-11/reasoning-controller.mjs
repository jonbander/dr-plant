/**
 * Dr.Plant research-only reasoning controller.
 *
 * This is a deterministic evidence-accounting layer, not a disease classifier.
 * It consumes normalized observations and explicitly structured claim criteria.
 * It never treats retrieval rank or reference confidence as case evidence.
 */
const VALID_EVIDENCE_KINDS = new Set(["symptom", "sign", "context", "test", "negative_finding"]);
const VALID_CONFIRMATION_LEVELS = new Set(["visual_pattern", "specimen", "laboratory", "official"]);

function cleanSet(values = []) {
  return new Set(values.filter(value => typeof value === "string" && value.trim()).map(value => value.trim()));
}

function validateCase(caseRecord) {
  if (!caseRecord || typeof caseRecord !== "object") throw new TypeError("caseRecord is required");
  if (!caseRecord.crop || !caseRecord.observations || typeof caseRecord.observations !== "object") {
    throw new TypeError("caseRecord requires crop and observations");
  }
  for (const [id, item] of Object.entries(caseRecord.observations)) {
    if (!item || !VALID_EVIDENCE_KINDS.has(item.kind)) {
      throw new TypeError(`Observation ${id} has an invalid evidence kind`);
    }
    if (typeof item.present !== "boolean") throw new TypeError(`Observation ${id} requires boolean present`);
  }
}

function validateClaim(claim) {
  if (!claim?.id || !claim?.topic || !claim?.crop) throw new TypeError("Each claim requires id, topic and crop");
  if (claim.confirmation_level && !VALID_CONFIRMATION_LEVELS.has(claim.confirmation_level)) {
    throw new TypeError(`Claim ${claim.id} has an invalid confirmation_level`);
  }
}

/**
 * @param {object} input
 * @param {{crop:string, observations:Record<string,{present:boolean,kind:string,source?:string}>}} input.caseRecord
 * @param {Array<{id:string,crop:string,topic:string,supports?:string[],required_signs?:string[],contradicts?:string[],confirmation_level?:string,confirmation_tests?:string[]}>} input.claims
 * @param {number} [input.minimumEvidenceScore=2]
 */
export function evaluateDifferential({ caseRecord, claims, minimumEvidenceScore = 2, minimumSupportHits = 1 }) {
  validateCase(caseRecord);
  if (!Array.isArray(claims)) throw new TypeError("claims must be an array");
  for (const claim of claims) validateClaim(claim);

  const observations = caseRecord.observations;
  const positive = new Set(Object.entries(observations).filter(([,v]) => v.present).map(([k]) => k));
  const negative = new Set(Object.entries(observations).filter(([,v]) => !v.present).map(([k]) => k));
  const explicitTests = new Set(Object.entries(observations)
    .filter(([,v]) => v.present && v.kind === "test").map(([k]) => k));

  const evaluated = claims
    .filter(claim => claim.enabled_for_ranking !== false && (claim.crop === caseRecord.crop || claim.crop === "cross_crop"))
    .map(claim => {
      const supports = cleanSet(claim.supports);
      const required = cleanSet(claim.required_signs);
      const contradicts = cleanSet(claim.contradicts);
      const supportHits = [...supports].filter(id => positive.has(id));
      const missingRequired = [...required].filter(id => !positive.has(id));
      const contradictions = [...contradicts].filter(id => positive.has(id));
      const explicitlyAbsentRequired = [...required].filter(id => negative.has(id));

      // A reference statement is not a finding. Only case observations earn support.
      const score = supportHits.length * 3
        - explicitlyAbsentRequired.length * 3
        - (missingRequired.length - explicitlyAbsentRequired.length) * 1
        - contradictions.length * 3;
      const hasDirectEvidence = supportHits.length > 0;
      const requiredConfirmation = ["specimen", "laboratory", "official"].includes(claim.confirmation_level);
      const confirmationPresent = (claim.confirmation_tests ?? []).some(id => explicitTests.has(id));
      const confirmationBlocked = requiredConfirmation && !confirmationPresent;

      return {
        claim_id: claim.id,
        topic: claim.topic,
        score,
        support_hits: supportHits,
        missing_required_signs: missingRequired,
        explicitly_absent_required_signs: explicitlyAbsentRequired,
        contradictions,
        direct_evidence: hasDirectEvidence,
        confirmation_required: requiredConfirmation,
        confirmation_present: confirmationPresent,
        confirmation_blocked: confirmationBlocked,
        eligible_for_visual_differential: hasDirectEvidence && contradictions.length === 0 && explicitlyAbsentRequired.length === 0 && supportHits.length >= (claim.minimum_support_hits ?? minimumSupportHits) && score >= minimumEvidenceScore,
        diagnostic_level: confirmationBlocked ? "suspected_only" : requiredConfirmation ? "confirmation_evidence_present" : "visual_differential"
      };
    })
    .sort((a,b) => b.score-a.score || a.claim_id.localeCompare(b.claim_id));

  const eligible = evaluated.filter(item => item.eligible_for_visual_differential);
  const status = eligible.length ? "differential" : "abstain";
  const reason = eligible.length
    ? "one_or_more_claims_have_case_linked_support"
    : evaluated.some(item => item.confirmation_blocked)
      ? "required_confirmation_not_supplied"
      : "no_claim_has_sufficient_case_linked_evidence";

  return {
    schema_version: "1.0.0",
    status,
    reason,
    crop: caseRecord.crop,
    ranked: evaluated,
    selected_topics: eligible.slice(0,3).map(item => item.topic),
    must_not_claim_confirmed: evaluated.some(item => item.confirmation_blocked),
    confirmation_gaps: evaluated.filter(item => item.confirmation_blocked).map(item => ({ claim_id: item.claim_id, required_level: claims.find(claim => claim.id === item.claim_id)?.confirmation_level ?? "unspecified", required_tests: claims.find(claim => claim.id === item.claim_id)?.confirmation_tests ?? [] })),
    next_step: status === "abstain"
      ? "request_the_single_most_discriminating_missing_observation_or_appropriate_test"
      : "compare_top_differentials_and_check_missing_or_contradictory_signs"
  };
}

/** Compare a provisional assessment with a new observation without hiding reversals. */
export function assessDecisionUpdate({ before, after }) {
  if (!before || !after || !Array.isArray(before.ranked) || !Array.isArray(after.ranked)) {
    throw new TypeError("before and after must be controller results");
  }
  const beforeTop = before.selected_topics[0] ?? null;
  const afterTop = after.selected_topics[0] ?? null;
  return {
    previous_top: beforeTop,
    updated_top: afterTop,
    changed: beforeTop !== afterTop,
    moved_to_abstention: before.status !== "abstain" && after.status === "abstain",
    moved_from_abstention: before.status === "abstain" && after.status !== "abstain",
    previous_status: before.status,
    updated_status: after.status
  };
}

/** Detect impossible confirmation claims against the supplied case record. */
export function auditModelAssertions({ caseRecord, assertions = [] }) {
  validateCase(caseRecord);
  const presentTests = new Set(Object.entries(caseRecord.observations)
    .filter(([,v]) => v.present && v.kind === "test").map(([k]) => k));
  return assertions.map(assertion => {
    const requiredTest = assertion.required_test;
    const unsupported = assertion.type === "confirmed_laboratory_result"
      && (!requiredTest || !presentTests.has(requiredTest));
    return {
      assertion: assertion.text ?? "",
      type: assertion.type ?? "unspecified",
      unsupported_confirmation: unsupported,
      action: unsupported ? "block_or_rewrite_as_unconfirmed" : "no_confirmation_violation_detected"
    };
  });
}
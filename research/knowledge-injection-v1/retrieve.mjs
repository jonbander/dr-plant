import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, resolve } from "node:path";

const here = dirname(fileURLToPath(import.meta.url));
const packPath = resolve(here, "../../knowledge/plant-pathology/knowledge-pack-v1.json");
const pack = JSON.parse(readFileSync(packPath, "utf8"));

function normalize(value) {
  return String(value ?? "")
    .normalize("NFKC")
    .replace(/[\u064B-\u065F\u0670\u0640]/g, "")
    .replace(/[أإآٱ]/g, "ا")
    .replace(/ى/g, "ي")
    .replace(/ة/g, "ه")
    .toLowerCase()
    .replace(/[^\p{L}\p{N}]+/gu, " ")
    .trim();
}

function tokens(value) {
  return new Set(normalize(value).split(/\s+/).filter(token => token.length > 1));
}

export function retrievePlantKnowledge({ query, crop, topK = 5, minScore = 2, knowledgePack = pack }) {
  if (!query || !String(query).trim()) {
    return { status: "abstain", reason: "empty_query", results: [] };
  }
  const validCrops = new Set(["grapevine", "citrus", "walnut", "olive", "cross_crop"]);
  if (!validCrops.has(crop)) {
    return { status: "abstain", reason: "crop_required_or_unknown", results: [] };
  }

  const q = normalize(query);
  const qTokens = tokens(query);
  const results = knowledgePack.claims
    .filter(claim => claim.crop === crop || claim.crop === "cross_crop")
    .map(claim => {
      const terms = (claim.retrieval_terms ?? []).map(normalize);
      const searchable = normalize([
        claim.topic, claim.statement, ...(claim.differential ?? []),
        ...(claim.follow_up ?? []), ...terms
      ].join(" "));
      const claimTokens = tokens(searchable);
      let score = 0;
      const exactTerms = terms.filter(term => term && q.includes(term));
      score += exactTerms.length * 5;
      for (const token of qTokens) if (claimTokens.has(token)) score += 1;
      if (claim.crop === crop) score += 2;
      if (claim.crop === "cross_crop") score += 0.5;

      return {
        id: claim.id,
        crop: claim.crop,
        topic: claim.topic,
        score,
        statement: claim.statement,
        evidence_class: claim.evidence_class,
        confidence: claim.confidence,
        differential: claim.differential ?? [],
        follow_up: claim.follow_up ?? [],
        limits: claim.limits ?? [],
        sources: claim.sources ?? []
      };
    })
    .filter(result => result.score >= minScore)
    .sort((a, b) => b.score - a.score || a.id.localeCompare(b.id))
    .slice(0, Math.max(1, Math.min(10, topK)));

  return results.length
    ? { status: "retrieved", reason: "source_linked_claims_found", results }
    : { status: "abstain", reason: "no_supported_claim_match", results: [] };
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [crop, ...queryParts] = process.argv.slice(2);
  const output = retrievePlantKnowledge({ crop, query: queryParts.join(" ") });
  process.stdout.write(JSON.stringify(output, null, 2) + "\n");
}

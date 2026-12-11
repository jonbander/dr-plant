import { retrievePlantKnowledge } from "./retrieve.mjs";

export function buildKnowledgeContext({ query, crop, topK = 5 }) {
  const retrieved = retrievePlantKnowledge({ query, crop, topK });
  if (retrieved.status !== "retrieved") {
    return {
      status: "abstain",
      reason: retrieved.reason,
      claimIds: [],
      context: [
        "No supported crop-specific reference claim was retrieved.",
        "Do not guess a diagnosis. Ask for the most useful missing context or recommend appropriate specimen/laboratory review."
      ].join("\n")
    };
  }

  const blocks = [
    "RESEARCH KNOWLEDGE CONTEXT — NOT A DIAGNOSIS",
    "Use the claims below as source-linked reference evidence. Separate symptoms, signs, associations and causal confirmation.",
    "Return a ranked differential when evidence overlaps. Allow mixed causes and abstain when the description is insufficient.",
    "Do not claim local prevalence, confirmed pathogen identity, treatment, pesticide or dose from this context alone.",
    `Crop: ${crop}`,
    `User description: ${query}`,
    ""
  ];

  for (const [index, item] of retrieved.results.entries()) {
    blocks.push(`[Claim ${index + 1}] ${item.id} — ${item.topic}`);
    blocks.push(`Reference statement: ${item.statement}`);
    blocks.push(`Evidence class: ${item.evidence_class}; confidence: ${item.confidence}`);
    if (item.differential.length) blocks.push(`Differential: ${item.differential.join("; ")}`);
    if (item.follow_up.length) blocks.push(`Next observations/tests: ${item.follow_up.join("; ")}`);
    if (item.limits.length) blocks.push(`Limits: ${item.limits.join("; ")}`);
    if (item.sources.length) blocks.push(`Source dossier refs: ${item.sources.join(", ")}`);
    blocks.push("");
  }

  return {
    status: "context_built",
    claimIds: retrieved.results.map(item => item.id),
    context: blocks.join("\n")
  };
}

if (process.argv[1] && process.argv[1].endsWith("build-context.mjs")) {
  const [crop, ...queryParts] = process.argv.slice(2);
  const result = buildKnowledgeContext({ crop, query: queryParts.join(" ") });
  process.stdout.write(JSON.stringify(result, null, 2) + "\n");
}

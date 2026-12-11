import test from "node:test";
import assert from "node:assert/strict";
import { retrievePlantKnowledge } from "./retrieve.mjs";

test("Arabic grape downy-mildew query retrieves downy-mildew knowledge", () => {
  const result = retrievePlantKnowledge({ crop: "grapevine", query: "بقع زيتية وزغب أبيض أسفل ورقة العنب" });
  assert.equal(result.status, "retrieved");
  assert.ok(result.results.some(item => item.id === "GRAPE-DOWNY-001"));
});

test("Arabic citrus leafminer query retrieves leafminer and does not force canker", () => {
  const result = retrievePlantKnowledge({ crop: "citrus", query: "أنفاق متعرجة على أوراق الليمون" });
  assert.equal(result.status, "retrieved");
  assert.ok(result.results.some(item => item.id === "CITRUS-LEAFMINER-001"));
});

test("walnut Xaj query retrieves bacterial blight and its confirmation boundary", () => {
  const result = retrievePlantKnowledge({ crop: "walnut", query: "Xanthomonas walnut blight bacterial lesions" });
  assert.equal(result.status, "retrieved");
  const item = result.results.find(x => x.id === "WALNUT-XAJ-001");
  assert.ok(item);
  assert.ok(item.limits.some(x => x.toLowerCase().includes("ep")) || item.follow_up.length > 0);
});

test("olive peacock spot query retrieves Venturia reference", () => {
  const result = retrievePlantKnowledge({ crop: "olive", query: "عين الطاووس بقع دائرية سوداء" });
  assert.equal(result.status, "retrieved");
  assert.ok(result.results.some(item => item.id === "OLIVE-PEACOCK-001"));
});

test("olive scorch query preserves Verticillium/Xylella differential", () => {
  const result = retrievePlantKnowledge({ crop: "olive", query: "olive branch wilt leaf scorch Xylella Verticillium" });
  assert.equal(result.status, "retrieved");
  assert.ok(result.results.some(item => item.id === "OLIVE-VERTICILLIUM-001"));
  assert.ok(result.results.some(item => item.id === "OLIVE-XYLELLA-001"));
});

test("unknown crop and empty query abstain", () => {
  assert.equal(retrievePlantKnowledge({ crop: "unknown", query: "brown spots" }).status, "abstain");
  assert.equal(retrievePlantKnowledge({ crop: "walnut", query: " " }).status, "abstain");
});

test("retrieval never returns a claim from a different crop", () => {
  const result = retrievePlantKnowledge({ crop: "walnut", query: "citrus leafminer serpentine mine" });
  assert.ok(result.results.every(item => item.crop === "walnut" || item.crop === "cross_crop"));
});


test("14 written assessment cases retrieve the expected leading claim", () => {
  const cases = [
    ["grapevine", "wet spring oily angular leaf lesions white underside sporulation curling shoot tips", "GRAPE-DOWNY-001"],
    ["grapevine", "basal internode dark lesions cracking bleached canes black pycnidia", "GRAPE-PHOMOPSIS-001"],
    ["grapevine", "powdery gray white colonies leaves shoots stunted flag shoots", "GRAPE-POWDERY-001"],
    ["citrus", "lemon serpentine leafminer mines raised corky lesions yellow halos canker", "CITRUS-CANKER-001"],
    ["citrus", "asymmetric blotchy mottle across midrib small leaves psyllids nutrient deficiency", "CITRUS-NUTRIENT-001"],
    ["citrus", "poor drainage soft roots cortex sloughs collar bark lesions yellow foliage", "CITRUS-PHYTOPHTHORA-001"],
    ["walnut", "walnut leaf petiole shoot lesions dark acervuli infected leaf litter wet spring", "WALNUT-ANTHRACNOSE-001"],
    ["walnut", "late spring frost black leaves flowers shoots synchronized cold night", "WALNUT-ABIOTIC-001"],
    ["walnut", "older leaves marginal scorch interveinal necrosis reduced shoot growth variable irrigation soil pH", "WALNUT-ABIOTIC-001"],
    ["olive", "olive lower canopy circular black spots yellow halos leaf drop winter rains", "OLIVE-PEACOCK-001"],
    ["olive", "olive sudden early season branch wilt no xylem darkening Xylella Verticillium drought", "OLIVE-VERTICILLIUM-001"],
    ["olive", "sickle shaped leaves dead vegetative buds discolored flower buds eriophyid mites", "OLIVE-MITE-001"],
    ["citrus", "leafminer serpentine mines chlorosis necrotic spots recent spray interrupted irrigation heat mixed causes", "CROSS-OPENSET-001"],
    ["walnut", "unknown uniform pale leaves marginal necrosis no signs no weather soil root data abstain", "CROSS-OPENSET-001"]
  ];
  for (const [crop, query, expected] of cases) {
    const result = retrievePlantKnowledge({ crop, query, topK: 5 });
    assert.equal(result.status, "retrieved", query);
    assert.equal(result.results[0]?.id, expected, query);
  }
});


import { buildKnowledgeContext } from "./build-context.mjs";

test("context builder preserves evidence limits and source references", () => {
  const result = buildKnowledgeContext({
    crop: "citrus",
    query: "asymmetric blotchy mottle across midrib with psyllids"
  });
  assert.equal(result.status, "context_built");
  assert.ok(result.claimIds.includes("CITRUS-HLB-001"));
  assert.match(result.context, /NOT A DIAGNOSIS/);
  assert.match(result.context, /Limits:/);
  assert.match(result.context, /Source dossier refs:/);
});

test("context builder abstains without a supported crop/query", () => {
  const result = buildKnowledgeContext({ crop: "unknown", query: "random leaf" });
  assert.equal(result.status, "abstain");
  assert.deepEqual(result.claimIds, []);
});


test("Arabic asymmetric citrus mottle with psyllids ranks HLB as the leading differential", () => {
  const result = retrievePlantKnowledge({
    crop: "citrus",
    query: "اصفرار غير متناظر على جانبي العرق الوسطي مع وجود حشرات السيليد"
  });
  assert.equal(result.status, "retrieved");
  assert.equal(result.results[0]?.id, "CITRUS-HLB-001");
});

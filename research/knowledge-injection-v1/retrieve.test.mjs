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

import fs from 'node:fs';
import assert from 'node:assert/strict';
const map=JSON.parse(fs.readFileSync(new URL('./four-crop-evidence-map-v1.json',import.meta.url),'utf8'));
const pack=JSON.parse(fs.readFileSync(new URL('../../knowledge/plant-pathology/knowledge-pack-v1.json',import.meta.url),'utf8'));
const claimIds=new Set(pack.claims.map(x=>x.id));
const featureIds=new Set(map.features.map(x=>x.id));
const mapIds=new Set(map.claims.map(x=>x.id));
const dossierFiles=fs.readdirSync(new URL('../../knowledge/plant-pathology/',import.meta.url));
const dossierNumbers=new Set(dossierFiles.map(name=>name.match(/^(\d+)-/)?.[1]).filter(Boolean).map(Number));
assert.equal(map.schema_version,'1.0.0');
assert.equal(map.claims.length,28,'all 28 crop-specific knowledge claims must be mapped; cross-crop abstention is represented as a rule');
assert.equal(new Set(map.features.map(x=>x.id)).size,map.features.length,'feature IDs must be unique');
assert.equal(mapIds.size,map.claims.length,'claim IDs must be unique');
for(const claim of map.claims){
 assert.ok(claimIds.has(claim.id),`unknown knowledge claim ${claim.id}`);
 assert.ok(['grapevine','citrus','olive','walnut'].includes(claim.crop),`invalid crop ${claim.crop}`);
 assert.ok(claim.supports.length>0,`${claim.id} has no support features`);
 assert.ok(claim.minimum_support_hits>=1 && claim.minimum_support_hits<=claim.supports.length,`${claim.id} invalid support gate`);
 for(const id of [...claim.supports,...claim.required_signs,...claim.contradicts,...(claim.confirmation_tests??[])]) assert.ok(featureIds.has(id),`${claim.id} references unknown feature ${id}`);
 for(const ref of claim.source_refs){ assert.ok(/^D\d+$/.test(ref),`${claim.id} has malformed source ref ${ref}`); assert.ok(dossierNumbers.has(Number(ref.slice(1))),`${claim.id} points to missing dossier ${ref}`); }
 assert.ok(claim.limits?.length,`${claim.id} needs explicit diagnostic limits`);
}
for(const feature of map.features){
 assert.ok(['grapevine','citrus','olive','walnut','cross_crop'].includes(feature.crop),`invalid feature crop ${feature.crop}`);
 assert.ok(['symptom','sign','context','test','negative_finding'].includes(feature.kind),`invalid feature kind ${feature.kind}`);
 assert.ok(feature.description && feature.sources?.length,`feature ${feature.id} needs description and provenance`);
 for(const ref of feature.sources) assert.ok(dossierNumbers.has(Number(ref.slice(1))),`feature ${feature.id} points to missing dossier ${ref}`);
}
for(const rule of map.abstention_rules){ assert.ok(rule.when.length && rule.action && rule.sources.length,`invalid abstention rule ${rule.id}`); for(const ref of rule.sources) assert.ok(dossierNumbers.has(Number(ref.slice(1))),`rule ${rule.id} points to missing dossier ${ref}`); }
console.log(`Evidence map valid: ${map.features.length} features, ${map.claims.length}/28 knowledge claims, ${map.abstention_rules.length} global rules.`);
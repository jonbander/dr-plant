# 19 — Cross-file consistency audit after dossiers 17–18 (2026-12-11)

## Scope
Compared the current branch index, source register, mastery ledger, prior audit 15, citrus dossier 17, grapevine/walnut update dossier 18, and the earlier canonical crop differentials. This is a consistency and ownership audit; it does not claim a fresh full review of every historical paper.

## Result
Dossiers 17 and 18 add meaningful evidence, but the current crop set is **not closed**. The most important result is that several apparent gaps are now better described, while species-level thrips diagnosis, local distribution, olive causal confirmation and European walnut leaf evidence remain open. No model, code, labels, runtime, weights or training artifacts were changed.

## 1. Canonical topic ownership

| Topic | Canonical detailed file | Supporting/overview files | Audit action |
|---|---|---|---|
| Citrus canker, scab, greasy-spot-like lesions, leaf miner, first-pass nutrition | 17 | 02, 04, 07, README | Keep detailed claims in 17; older summaries should link, not duplicate. |
| Grapevine foliar differential, Esca, downy/powdery mildew and nutrient/abiotic mimics | 08 plus 16 for powdery mildew genotype evidence | 02, 04, 07 | 18 supplements but does not replace the disease-cycle differential in 08. |
| Grapevine erineum mite and thrips evidence | 18 | 08, 16, 04, 07 | 18 owns current evidence limits; do not promote thrips to a confirmed image diagnosis. |
| Walnut classic leaf anthracnose (Ophiognomonia leptostyla) and downy mildew | 14 | 02, 10, 07 | Keep O. leptostyla leaf evidence distinct from fruit-only Colletotrichum. |
| French walnut Colletotrichum fruit anthracnose and branch dieback/fruit blight | 18 | 10, 12, 04, 07 | Tissue-specific update belongs in 18; do not infer leaf causation. |
| Walnut bacterial blight Xaj leaf/fruit biology | 10 and 16; 18 adds tissue caveats | 02, 07 | Keep wetness/temperature and tissue age evidence; no local validation claim. |
| Olive peacock spot vs Pseudocercospora leaf spot | 09 and 13 | 02, 05, 12, 16, 07 | Still needs stronger species-specific pathogenicity/microscopy and mixed-infection evidence. |

## 2. Stale statements identified and corrected

- Source register 04 still said full-text inspection was needed for citrus canker/scab/greasy spot/leaf miner. This became stale after file 17. Replace with: first structured L2 synthesis exists; current official distribution/protocol checks and local field validation remain open.
- Source register 04 still described grape mite/thrips/nutrient dossiers as wholly absent. File 18 now provides a preliminary evidence update; species-specific thrips diagnosis and local confirmation remain open.
- README previously cited files 15 and 16 as the only audit/gap-closure records. Add this audit and dossiers 17–18 to the index.
- Ledger 07 remains the single active mastery record. Keep L1/L2 distinctions: an abstract-only source does not become full-text evidence because a later dossier discusses the topic.

## 3. Scientific consistency checks

### Citrus
- Do not equate Spanish greasy-spot-like lesions with Zasmidium citri-griseum. The 2017 Spain/Panama study identified Spanish isolates as Amycosphaerella africana; the tested Spanish isolates did not reproduce symptoms on Ortanique. Etiology remained unresolved in that experiment.
- Keep the Panamanian Z. citri-griseum-complex pathogenicity result geographically and experimentally bounded.
- EFSA 2017's EU status for Elsinoë is historical; do not present it as a current distribution check.
- MALDI-TOF and LAMP are laboratory methods, not image-based field diagnosis.
- Brazilian citrus nutrient ranges and Pakistani leaf-miner climate observations are not Syrian/Mediterranean thresholds.

### Grapevine
- The 2020 Hungarian E. necator genotype evidence rejects a simple A=flag-shoot/B=chasmothecia rule; do not universalize Hungarian population results.
- The 2026 European vineyard review establishes that D. reuteri, F. occidentalis and Thrips spp. are grapevine-associated taxa in its review scope, but does not provide a validated species-specific leaf symptom key.
- Generic thrips scars remain nonspecific; C. vitis erineum morphology is a phenotype clue, not species/strain proof.
- K/Mg/Fe deficiency symptom descriptions come from controlled experiments and depend on leaf age, cultivar, rootstock and nitrogen form; they are not universal visual thresholds.

### Walnut
- French 2018 Colletotrichum pathogenicity tests described in the paper were on fruit; do not attribute leaf lesions to those isolates.
- French 2025 branch dieback/fruit blight study sampled twigs and husks; do not treat it as a leaf-lesion cohort.
- O. leptostyla remains the canonical classic walnut leaf anthracnose differential in dossier 14; European cultivar-stratified leaf evidence is still inadequate.

### Olive
- Association, isolation and DNA detection in the 2019 community study do not prove each organism caused each lesion.
- The 2026 Palestinian morphology report remains unconfirmed molecularly as already stated in dossier 16.
- The causal separation and mixed-infection problem is not closed.

## 4. Ledger and evidence-quality rules

- L2 means the available full indexed text was actually read and structured; abstract-only sources remain L1.
- L3 is provisional where a differential is reasoned from evidence but not tested against unseen cases.
- No crop/disease reaches L4 without blind, varied, independently scored cases.
- No crop/disease reaches L5 without expert-confirmed local field cases and suitable laboratory evidence.
- Keep tissue type explicit: leaf, twig, wood, bud, fruit, husk and root evidence are not interchangeable.
- Keep taxonomy, host/cultivar, geography, season, sample size, test design and causal evidence attached to each claim.

## 5. Remaining closure blockers, in priority order

1. **Olive:** obtain species-specific microscopy, pathogenicity and mixed-infection studies for Venturia oleaginea and Pseudocercospora cladosporioides; establish a better leaf differential.
2. **Walnut:** find European/France leaf-specific O. leptostyla phenology and cultivar susceptibility, plus leaf-focused Xaj field evidence.
3. **Grapevine:** complete French/European E. necator phenology and cultivar differential; retrieve full-text C. vitis morphology/seasonality studies; locate specimen-linked grapevine thrips studies.
4. **Citrus:** verify current official EPPO/EU and Mediterranean distribution/diagnostic standards; study citrus mites/thrips and resolve Mediterranean greasy-spot-like etiology; calibrate nutrient/abiotic differential to Mediterranean soils/rootstocks/water.
5. **All four crops:** add regional expert-reviewed field cases and unseen case exercises. Without them, L4/L5 cannot be claimed.

## 6. Final audit decision
The branch has improved source traceability and topic ownership. Files 17 and 18 are accepted as knowledge updates, not as proof that the four crops are fully closed. Continue reading the remaining crop gaps and update the ledger after each substantive source batch. After the next 2–3 dossiers, repeat this audit before considering any new crop or any future model integration.

**No model, training, runtime, code, labels or weights were changed.**

# 54 — Four-crop taxonomy normalization and source-to-claim consistency audit (2026-12-11)

## 1. Audit method

This audit compares the crop scope inventory (52), new disease dossiers (48–53), source register (04), learning ledger (07), crop foundation (02), and prior diagnostic/ontology audits (25, 37, 38, 41, 42, 45). It does not treat a folder label, database synonym, old taxonomic name, or organism detection as a confirmed causal diagnosis.

Evidence statements are normalized to these classes:
- **S — symptom:** visible host response only.
- **G — sign:** visible structure/product of a causal organism (e.g., pycnidia, acervuli, conidiation, frass).
- **A — association:** organism repeatedly found with a syndrome/tissue.
- **P — pathogenicity:** symptoms reproduced under stated inoculation conditions.
- **C — causal confirmation:** suitable isolation/molecular/diagnostic evidence plus context, with pathogenicity/re-isolation where necessary.
- **F — field-confirmed case:** independent expert assessment and suitable lab support where indicated.

No claim should be silently promoted from S to G/A/P/C/F.

## 2. Canonical taxonomy and synonym map

| Crop | Canonical working name in reference | Historical/alternate names to preserve | Normalization rule |
|---|---|---|---|
| Grapevine downy mildew | *Plasmopara viticola* | grape downy mildew | Oomycete; do not classify as true fungus |
| Grapevine powdery mildew | *Erysiphe necator* | *Uncinula necator* | Obligate biotroph; flag-shoot symptom is not genotype proof |
| Grapevine black rot | *Guignardia bidwellii* | *Phyllosticta ampelicida* appears in some taxonomy | Keep source-specific accepted-name mapping and pycnidia evidence |
| Grapevine excoriose | *Diaporthe ampelina* | *Phomopsis viticola* | Store legacy synonym; use basal shoot/wood/pycnidia context |
| Grapevine anthracnose | *Elsinoë ampelina* | older literature may vary | Do not confuse with excoriose; bird's-eye berry and shot-hole leaf syndrome |
| Grapevine Botrytis | *Botrytis cinerea* | gray mold; noble rot under particular conditions | Distinguish pathogenic gray rot from intentionally valued noble rot; tissue/season context |
| Grapevine trunk disease | Syndrome/complex, not one species | Esca/GLSD; Eutypa dieback; Botryosphaeria dieback | Keep syndrome and causal taxa separate; leaf-only evidence is insufficient |
| Citrus canker | *Xanthomonas citri* subsp. *citri* | *X. axonopodis* pv. *citri* (older usage) | Preserve EPPO pathovar/subspecies scope; don't conflate with citrus bacterial spot |
| Citrus HLB | *Candidatus Liberibacter* spp. | CLas/CLaf/CLam by species | Separate vector presence, symptom suspicion and pathogen confirmation |
| Citrus greasy spot | *Zasmidium citri-griseum* | *Mycosphaerella citri* | Synonym alias; long latency and paired leaf-surface symptoms |
| Citrus melanose | *Diaporthe citri* | *Phomopsis citri* in older literature | Dead-wood inoculum; don't merge with citrus canker |
| Citrus scab | *Elsinoë fawcettii* (host/pathotype context) | *Sphaceloma fawcettii* in older literature | Preserve host-specific scab complex; avoid species assignment from wart-like lesion alone |
| Citrus Alternaria brown spot | *Alternaria alternata* pathotype/population context | older pathotype/taxon labels vary | Keep host/cultivar and toxin/population context; don't make toxin gene a universal diagnostic marker |
| Walnut bacterial blight | *Xanthomonas arboricola* pv. *juglandis* (Xaj) | *Xanthomonas juglandis*; *X. campestris* pv. *juglandis* in historic sources | Use pathovar-specific label; current EPPO catalogue gap remains explicit |
| Walnut anthracnose | *Ophiognomonia leptostyla* | *Gnomonia leptostyla*; *Marssonina juglandis* in historic/anamorph literature | Keep historical labels searchable; confirm current accepted name with taxonomic source |
| Walnut secondary leaf fungi | Organism-specific, region-scoped | e.g., *Nothophoma quercina* reports | Never elevate a single regional report to universal walnut diagnosis |
| Olive peacock spot | *Venturia oleaginea* | *Spilocaea oleagina*; *Fusicladium oleagineum* | One disease entity with legacy names; preserve author/date |
| Olive cercosporiosis | *Pseudocercospora cladosporioides* | *Cercospora cladosporioides*; *Mycocentrospora cladosporioides* | Historical source names are aliases pending taxonomy reference; keep underside sporulation clue |
| Olive anthracnose | *Colletotrichum* spp. complex | *C. acutatum* complex, *C. gloeosporioides* complex; older *C. clavatum* reclassification | Never map to one species from visual morphology or colony colour |
| Olive knot | *Pseudomonas savastanoi* pv. *savastanoi* | *P. syringae* pv. *savastanoi* in older usage | Gall/woody-organ syndrome; not leaf-only diagnosis |
| Olive Verticillium wilt | *Verticillium dahliae* | defoliating and non-defoliating pathotypes/strains | Keep pathotype as a distinct field; xylem darkening may be absent in olive |
| Olive Xylella decline | *Xylella fastidiosa* (subspecies assignment requires testing) | OQDS/CoDiRO are syndrome labels, not taxa | Do not infer pathogen/subspecies from scorch or syndrome name |

**Important:** This is a working normalization map, not a substitute for current nomenclatural databases. Where older references conflict, keep raw source wording, accepted-name candidate, synonym confidence and the taxonomic source/date in structured metadata. Do not overwrite historical source labels.

## 3. Claim-to-source audit: high-impact claims

| Claim used in reasoning | Primary/authoritative support | Evidence class | Confidence and boundary |
|---|---|---|---|
| Grapevine downy mildew is an oomycete with oil spots and wetness-associated underside sporulation | UC IPM + INRAE Ephytia (dossiers 14, 48) | S/G + biology | High at reference level; source-region timing not universal |
| Grapevine powdery mildew has bud-mycelium and cleistothecia overwintering routes | INRAE Ephytia; 2020 Hungarian study (16, 51) | Biology + field study | High for two routes; flag-shoot genotype shortcut rejected |
| Grapevine black rot has pycnidia and multi-organ lesions | INRAE Ephytia (49) | S/G | High reference-level morphology; confirm organism if species claim needed |
| Excoriose and anthracnose can resemble one another | INRAE Ephytia (49, 53) | S/differential | High; inspect shoot/wood/berry signs and avoid single-lesion certainty |
| Citrus leafminer wounds can increase canker entry | USDA APHIS and UF/IFAS (47, 50) | Mechanistic association | High general interaction; leafminer is not the bacterial vector |
| Citrus HLB blotchy mottle is asymmetric and requires molecular confirmation | UF/IFAS + EPPO/official diagnostic framework (45, 50) | S + diagnostic boundary | High; local pathogen presence not implied |
| Greasy spot has long latency and leaf-litter inoculum | UF/IFAS 2026–2029 chapter (50) | Biology | High in source context; regional epidemiology differs |
| Walnut Xaj survives in buds and rain supports spread | UC IPM + Moragón et al. (45, 48) | Biology/epidemiology | High reference-level; no validated EPPO PM7 identified in catalogue check |
| Walnut anthracnose is multi-organ and litter-borne | UC IPM + PNW handbook + Frontiers study (46, 49) | S/G + biology | High reference-level; multiple fungi can cause similar leaf necrosis |
| Olive peacock spot is latent/wetness-associated and can drive defoliation | UC IPM + review (48, 51) | S + biology | High reference-level; California wetness thresholds not transferable |
| Olive cercosporiosis can show upper chlorosis and underside black conidial growth | UC IPM (48) | S/G | Moderate-high; species-level field causal confirmation remains incomplete in some surveys |
| Olive anthracnose involves multiple *Colletotrichum* species/complexes | Brugneti et al. 2026 (49) | Review/taxonomy | High for diversity; no single species can be inferred from symptoms |
| Olive Verticillium may lack obvious xylem darkening | UC IPM (51, 53) | Diagnostic caveat | High source-level; full source retrieval was limited to extract |
| Olive Xylella cannot be diagnosed from scorch alone | EPPO PM7/24 and IPPC DP25 (45) | Official diagnostic standard | High; official sampling and molecular confirmation required |

## 4. Contradiction and overclaim audit

1. **Powdery mildew flag shoots:** older shorthand linking flag shoots exclusively to genotype A is rejected. The branch now states two overwintering routes but no genotype inference from visual flag symptoms.
2. **Grape Leaf Blight dataset label:** remains a source-folder label. It is not normalized to *Pseudocercospora vitis* or any pathogen without pathogen-specific annotation evidence.
3. **Citrus canker vs bacterial blight:** generic Xanthomonas folder labels are not automatically equivalent to EPPO's *X. citri* subsp. *citri* pathosystem; preserve source string and diagnostic uncertainty.
4. **Citrus leafminer and canker:** leafminer wounds can increase infection susceptibility; leafminer is not the canker bacterium vector.
5. **Walnut anthracnose:** old *Gnomonia/Marssonina* names must not be treated as distinct diseases without taxonomy review; several fungi may cause walnut leaf necrosis.
6. **Olive peacock spot vs Cercospora:** do not merge into generic “olive leaf spot”; surface signs and taxonomy differ.
7. **Olive anthracnose:** older one-species *C. acutatum* or *C. gloeosporioides* labels are insufficient; current review reports multiple associated species and morphology is plastic.
8. **Olive mite labels:** dataset leaf-only *Aculus olearius* label is not accepted as specimen-confirmed species identification.
9. **Olive Xylella vs Verticillium vs abiotic scorch:** retain separate syndrome branches and mandatory lab/context boundaries.
10. **Nutrient diagnosis:** visual pattern is a screening clue; tissue/soil/root context is required before assigning element deficiency.

No unresolved contradiction above is silently discarded; each is retained as a caution or bounded claim.

## 5. Duplicate control and canonical ownership

- Taxonomy and label normalization: this dossier 54.
- Crop disease mechanisms and differentials: dossiers 48–53.
- Pest life cycles and pest guild differentials: dossier 47 and 43.
- Official diagnostic standards: dossier 45.
- Pilot error/label ontology issues: dossiers 37, 38, 41, 42.
- Source provenance: register 04.
- Current learning state: ledger 07.

Historical files remain immutable records. When the same fact appears in several files, the latest topic-specific dossier is canonical; prior notes are supporting/historical and must not be copied into the final knowledge pack as separate duplicate claims.

## 6. Remaining audit actions

- [ ] Add machine-readable canonical taxonomy and synonym table with source IDs and confidence fields.
- [ ] Link each claim in the final injection pack to its supporting source ID and evidence class.
- [ ] Run duplicate/contradiction lint across the assembled four-crop knowledge pack.
- [ ] Run text-only adversarial reasoning test using newly authored cases not used in previous pilot packs.
- [ ] Close Track A only if the test reveals no critical unaddressed theoretical gap; otherwise add targeted dossier.

## 7. Status

This audit resolves the main high-impact taxonomy and claim-level contradictions identified in the existing dossiers. It is a manual cross-file audit, not yet an automated repository-wide linter. Track A remains open only for machine-readable packaging, duplicate/contradiction lint and the written-only adversarial reasoning assessment. Track B remains separate and open. No model, training, runtime, labels or weights changed.

# 15 — Knowledge-base consistency audit (2026-12-10)

## Scope and method
Reviewed current knowledge branch files 01–14, source register (04), mastery ledger (07), and index (README). This is a content-structure audit, not a new scientific review of every cited paper. Findings distinguish intentional layered repetition from stale or conflicting records.

## Executive result
The knowledge base is scientifically cautious in several important places, but its organization has accumulated duplicated summaries and at least one stale learning-status entry. Detailed disease dossiers should remain the source of truth; overview and source-register files should point to them rather than repeat full biology.

## 1. Confirmed duplication / overlap

| Topic | Files | Finding | Required handling |
|---|---|---|---|
| Esca / GLSD | 02, 05, 08, 12 | Core syndrome, wood-pathogen complex, variable foliar expression and limits of leaf-only diagnosis recur at overview, deep-reading and advanced-interpretation levels. | Keep 02 as short overview; 05 as core biology reading; 08 as field differential; 12 only for newer physiology/mycobiome evidence. Avoid copying explanatory paragraphs. |
| Olive peacock spot vs Cercospora | 02, 05, 09, 13 | Lesion morphology, overlap, latent infection and detection-vs-causation recur. | 09 is primary field differential; 05 foundational deep reading; 13 broader decline/scorch mimics. Link rather than duplicate tables. |
| Walnut blight / anthracnose | 02, 10, 12, 14 | Bacterial blight and fungal leaf spots recur; 10 and 14 both cover O. leptostyla and overlap with Xaj. | 10 remains walnut field differential; 14 deeper morphology/pathogenicity reading. 12 remains twig/husk dieback evidence only. |
| Grapevine downy mildew | 02, 08, 14 | Disease cycle and oil-spot / underside sporulation summary recur. | 08 is field differential; 14 carries deeper litter/oospore evidence; 02 is brief overview only. |
| Diagnostic exercises | 06, 11, 14 | Some scenarios test the same concepts (olive lesions, walnut senescence/anthracnose, grape mildew). | Keep 06 as introductory calibration, 11 as multi-crop case bank, and 14 questions as reading-comprehension checks; do not count them as independent validation. |

## 2. Stale or inconsistent learning records

1. **Walnut anthracnose status conflict in file 07.** The earlier main learning table said Ophiognomonia leptostyla had not yet been fully read and gave L1–L2; a later advanced entry recorded a full indexed morphology/phylogeny/pathogenicity study and gave L2–L3. The later entry reflects subsequent work and supersedes the earlier statement. The ledger has been consolidated so the stale statement no longer appears as current status.
2. **Repeated section headings in file 07.** Three separate headings named “New advanced reading entries” and a later “New crop-specific learning entries” fragmented the learning history and increased the risk of contradictory status. They have been consolidated into one topic table.
3. **Grapevine downy mildew source descriptions.** The ledger contained multiple source descriptions/years (2022 review, 2024 review, selected epidemiology study), while file 14 specifically records the 2022 review and 2025 litter/oospore study. These are separate sources and must not be silently treated as one. The dossier's explicit source list controls what was read for dossier 14.
4. **Walnut Colletotrichum scope.** The French 2025 study in file 12 concerns twigs/husks/fruit blight, not a dedicated leaf-lesion cohort. It must not be counted as evidence that Colletotrichum caused observed leaf spots. Keep tissue-specific claims separate.

## 3. Scientific disagreements that are not automatically contradictions

- Different temperature, humidity or leaf-wetness values across studies must remain attached to study design, cultivar, tissue, region and experimental conditions. Do not average them into a universal threshold.
- Walnut anthracnose and Xaj symptoms overlap. A source describing one clue more strongly does not invalidate the other; neither should become a single-feature visual rule.
- Detection, isolation, association, pathogenicity under inoculation, reisolation and field confirmation are distinct evidence levels. Never collapse them into “confirmed cause.”
- A pathogen reported from China, Portugal, Italy or Switzerland is not evidence of its prevalence on the Syrian coast or throughout France.
- Absence of visible downy mildew sporulation during a dry inspection does not contradict humidity-dependent sporulation.

## 4. Source-quality and coverage flags

- File 04 distinguishes full-text reading, abstract-only inspection and pending review; retain this distinction.
- Citrus remains substantially less mature than grape, olive and walnut: several sources are excerpt-level or pending full reading.
- Grape Erysiphe necator, mites and thrips still need deeper source-based work; limited morphology review is not mastery.
- Syrian-coast field validation, cultivar-stratified cases, expert-reviewed images and blind testing remain absent. No L4/L5 claim is justified from literature notes alone.

## 5. Canonical ownership rules going forward

1. README: navigation and scope only.
2. Files 01–03: general framework and image-to-field principles; do not repeat crop-specific deep biology.
3. File 04: source metadata and evidence policy; source status must match what was actually read.
4. Files 08–10: canonical crop-specific field differentials for grape, olive and walnut.
5. Files 05, 12 and 14: deep-reading / advanced evidence records; add new evidence and its limits, then update the relevant canonical differential concisely.
6. Files 06 and 11: reasoning exercises; do not count reading-comprehension prompts as blind validation.
7. File 07: one current mastery status per topic. Newer evidence supersedes older status explicitly; keep history in audit notes, not conflicting live rows.
8. Every diagnosis-changing claim should carry tissue, host/cultivar if known, geography, study type and confidence/evidence class.

## 6. Audit outcome
- Stale walnut learning status and fragmented duplicate ledger sections: corrected in file 07.
- Repeated subject matter across dossiers: classified as intentional layered coverage with canonical ownership rules; no scientific claim was deleted merely because it appeared more than once.
- No model, training data, weights, runtime or application code was changed.

## Next audit trigger
Repeat after every 2–3 substantive dossiers or whenever new evidence changes taxonomy, causal interpretation, diagnostic morphology or regional distribution. Compare new claims against files 02, 04, 07–10 and the relevant deep-reading dossier before committing.

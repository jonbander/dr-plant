# 36 — Four-crop pilot summary and error-driven knowledge closure priorities (2026-12-11)

## What was actually tested

A 20-case exploratory semi-blind image-label matching pilot was completed for each of the four currently scoped crops. In every run, the case-to-label mapping was withheld until predictions were submitted, but dataset identity and source class set were known in the same conversation. All answer keys are now public; these packs are unlocked development/reference material and must not be reused as fresh blind tests.

| Crop | Source/pilot context | Cases | Top-1 match | Macro F1 | Interpretation |
|---|---|---:|---:|---:|---|
| Grapevine | GVLiD expertized field images, French context | 20 | 55% | ≈0.50 | Weak-to-moderate visual label matching; main confusion Leaf Blight vs Healthy |
| Citrus/lemon | Bangladesh lemon original dataset, orchard-source context; image-specific background unknown | 20 | 40% | 0.399 | Weak; several categories not correctly top-1; source archive had a cross-class duplicate conflict |
| Walnut | Halabja–Hawraman natural outdoor orchard images, expert visual labels | 20 | 85% | 0.845 | Strong only within a narrow four-class pilot (mite, lace bug, healthy, necrosis); does not test Xaj/O. leptostyla |
| Olive | Denizli dataset, detached leaves on light background, agricultural-engineer labels | 20 | 45% | 0.422 | Weak; Healthy vs Aculus confusion; not field-scene testing |

Descriptive pooled top-1 match: 45/80 = 56.25%. **Do not treat this as a general diagnostic accuracy estimate.** The datasets have different class scopes, acquisition settings, source-label reliability and sampling. Nominal top-3 for olive was deliberately marked non-informative because all three source labels were included in each differential; walnut top-3 also needs cautious interpretation due the known class set.

## Source-quality warnings that affect interpretation

- Grapevine: the source label taxonomy includes visual categories; individual pathogen confirmation is not universal.
- Citrus: the 1,354-image lemon source contained two exact duplicate groups, including a Healthy Leaf/Sooty Mould cross-class conflict; those members were excluded from the sample. Case-level lab confirmation/tree grouping is absent.
- Walnut: the public Halabja source metadata contained 51 exact duplicate groups across class folders (all cross-class conflicts); all duplicate members were excluded from the selected pack. The selected 20 were hash/pHash screened.
- Olive: the original 3,400-image source had 84 exact duplicate groups, including train/test leakage; all duplicate-group members were excluded. The selected images are detached leaves against a controlled light background, and source labels are visual engineer-assigned categories.
- No pilot was a fully independent Gold diagnostic evaluation; none establishes Syrian-coast field validation.

## Error-driven priorities (knowledge-only)

### 1. Citrus/lemon — highest priority
- Strengthen evidence-based separation of Citrus Canker vs Anthracnose vs Bacterial Blight (lesion morphology, raised/corky signs, halo patterns, tissue scope and the limits of image-only diagnosis).
- Distinguish true nutrient deficiency patterns from localized pathogen/pest lesions and account for leaf age, flush, cultivar and whole-canopy distribution.
- Sharpen spider-mite signs versus sooty mould, leafminer-like mines and viral curling; avoid treating broad folder labels as causal diagnoses.
- Preserve explicit uncertainty and lab referral for pathogen-specific claims.

### 2. Olive — highest priority
- Reduce Healthy vs Aculus olearius confusion: symptom distribution, bronzing/stippling, underside inspection, mite detection and the limits of detached-leaf images.
- Compare peacock-spot concentric lesions with Cercosporiosis/sooty underside signs and abiotic stress.
- Keep Xylella-associated decline separate from fungal leaf spots; scorch alone is not diagnostic.

### 3. Grapevine
- Improve Leaf Blight vs Healthy distinction without overgeneralizing source-specific label rules.
- Recheck Esca, powdery mildew, mites, nutrient chlorosis and abiotic stress as differential confounders; require organ and stage context.

### 4. Walnut
- The four-class pilot does not cover the core walnut differential. Prioritize Xaj bacterial blight vs Ophiognomonia leptostyla brown spot, other fungi, senescence, drought/heat and leaf-age effects.
- Public raw field datasets with expert/lab references remain unavailable or incomplete; source acquisition and label evidence need a separate qualification step.

## Next test standard

For a future true blind batch:
1. Freeze a new knowledge commit and pre-register the pass threshold.
2. Use new cases not present in these unlocked packs.
3. Keep the source identity, class list, filenames, labels and reference evidence sealed from the diagnostic model.
4. Have an independent custodian adjudicate reference labels; Gold pathogen-specific cases need appropriate lab/microscopy evidence where feasible.
5. Group splits by orchard/tree/source and remove exact/perceptual duplicates.
6. Report top-1, meaningful top-3, macro-F1, calibration, abstention coverage, false confident calls and uncertainty intervals.
7. Do not update knowledge until the sealed batch is complete; after unlock, document errors and use a new unseen set for any retest.

**Readiness statement:** the four-crop pilot stage is complete as an initial failure-finding baseline. Expert-like mastery is not established; L4 remains unearned and L5 field validation is not achieved. This next phase remains knowledge consolidation only—no training, model/runtime/code/weights or integration changes.


## Olive source-label caveat after dossier 38
The olive pilot's five Healthy→Aculus top-1 errors plausibly reflect the naturally silvery abaxial trichomes of mature olive leaves; the sample's leaf-side orientation was unknown. The source label “Aculus olearius” is also taxonomically unverified for leaf-only images: a Greek eriophyid reference reports this species on inflorescences/young fruit in its regional observations, while other olive mites have leaf symptoms. See dossier 38. This reinforces that the 45% result is controlled-background visual label matching, not species-confirmed diagnosis.


## Walnut pilot artifact pointers
- Pack preparation: dossier 39 — https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/39-walnut-pilot-case-pack-v1-preparation-2026-12-11.md
- Semi-blind results: dossier 40 — https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/40-walnut-pilot-semi-blind-results-2026-12-11.md


## Grapevine pilot error audit pointer
Dossier 41 records the 0/5 top-1 Leaf Blight category failure and the GVLiD source ontology boundary. The dataset's Leaf Blight folder is an expert visual lesion category without a pathogen-specific definition in the paper's described annotation procedure; this is a source-label limitation, not proof of mislabeled images. Black Rot/Esca were each 4/5 top-1; Healthy was 3/5. No retest was run after knowledge review.


## Walnut core-disease test readiness pointer
Dossier 42 records the Xaj vs *Ophiognomonia leptostyla* differential and the lack of a qualified open field case set for these pathogens. The Halabja 85% pilot did not test them; a full walnut differential blind Gold test is not yet ready. https://github.com/jonbander/dr-plant/blob/knowledge/plant-pathology-foundation-v1-2026-12-10/knowledge/plant-pathology/42-walnut-core-disease-blind-test-readiness-gap-xaj-vs-ophiognomonia-2026-12-11.md

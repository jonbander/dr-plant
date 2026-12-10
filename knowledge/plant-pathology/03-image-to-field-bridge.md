# 03 — From plant pathology knowledge to real-world image reasoning

## 1. Why high benchmark accuracy is not field expertise

A model may classify a controlled leaf image correctly while failing on an orchard photograph. Real images contain variable lighting, shadows, dust, rain droplets, overlapping leaves, background vegetation, mixed symptoms, multiple organisms, different cultivars and growth stages. A leaf may also be affected by more than one stressor.

A 2024 review of AI-based plant disease detection identifies recurring limitations: controlled-environment datasets, field acquisition variability, similar symptoms across diseases, class imbalance, geographic variation, and multiple concurrent diseases or pests. These limitations are directly relevant to Dr.Plant's deployment goals.

## 2. Required inference stages

The image system should not jump directly from pixels to a disease name. It should produce intermediate evidence:

1. **Image quality and scene:** blur, exposure, occlusion, leaf visibility, background, scale.
2. **Host and organ:** crop family/species when identifiable; leaf, shoot, fruit or other organ; leaf age if inferable.
3. **Phenotype observations:** lesion geometry, color, texture, distribution, margin, vein relationship, deformation, mines, stippling, chlorosis, necrosis.
4. **Surface-specific evidence:** upper/lower surface, visible mycelium/sporulation, ooze, insects, mites, eggs, webbing, frass.
5. **Context integration:** location, date/season, weather, orchard history, cultivar, irrigation and spray history.
6. **Differential candidates:** rank a small set of candidate causes and state supporting/contradicting evidence.
7. **Next evidence:** request another view, magnification, whole-tree image, healthy comparison, weather context or laboratory test.
8. **Calibrated output:** observed / compatible / suspected / probable / confirmed, with abstention when necessary.

## 3. What a single leaf photo cannot reliably establish

A single photo generally cannot establish:
- the exact pathogen species or strain;
- whether a fungal-looking lesion is primary or secondary colonization;
- whether yellowing is a specific nutrient deficiency;
- whether a trunk disease caused a particular foliar symptom;
- whether the plant has a mixed infection;
- the prevalence or economic importance of a disease in an orchard;
- whether an organism is present but not visible;
- local quarantine/regulatory status.

Do not present these as known facts without additional evidence.

## 4. Multi-view evidence protocol

A field case should include, when possible:
- whole tree/canopy;
- affected branch and shoot;
- leaf upper surface;
- leaf lower surface;
- close-up with scale;
- healthy comparison leaf from the same cultivar and flush;
- affected fruit/twig/trunk if relevant;
- site/date/cultivar and weather/management history.

If the app only receives one image, its output must disclose that contextual evidence is missing.

## 5. Knowledge representation for machine use

Each disease record should eventually be stored as structured data with fields such as:

- `disease_id`, common names, accepted pathogen name and synonyms;
- host species/cultivars and affected organs;
- pathogen class (fungus, oomycete, bacterium, virus, pest, abiotic);
- primary and secondary symptoms;
- visible signs;
- lesion morphology and leaf-surface location;
- symptom distribution by leaf age, shoot, canopy and orchard;
- disease cycle, inoculum source, dispersal and infection conditions;
- phenology and weather associations;
- differential diagnoses with discriminating features;
- laboratory confirmation methods;
- geographic evidence and known transfer limits;
- evidence level, source citations, publication/version date;
- confidence limitations and abstention triggers.

Keep raw observations separate from interpretations. A record such as “brown irregular lesion with yellow halo on young walnut leaf” is an observation; “walnut blight” is a hypothesis.

## 6. Model output contract (proposed)

The diagnostic engine should return:
- **Host identification:** known / likely / unknown.
- **Observed features:** plain-language list, no causal claims.
- **Candidate causes:** ranked list with evidence-for and evidence-against.
- **Alternative category check:** pathogen vs pest vs abiotic vs normal development.
- **Confidence level:** calibrated and evidence-based.
- **Missing evidence:** exact extra photo/context needed.
- **Confirmation route:** microscopy/lab test/expert referral when necessary.
- **Safety note:** no pesticide prescription or irreversible action based only on image triage.

## 7. Evaluation design implications

Knowledge evaluation must be separate from image-model evaluation:
- Can the system distinguish symptom from sign?
- Can it recognize noninfectious mimics?
- Can it identify missing context and ask a discriminating question?
- Can it avoid false pathogen certainty?
- Can it distinguish closely related diseases (e.g. grape downy vs powdery mildew; olive peacock vs Cercospora leaf spot)?
- Can it explain why two candidates remain plausible?
- Does it abstain on out-of-scope crops/diseases?

Image evaluation should later use field-held-out data, tree/orchard-aware splits, duplicate/leakage checks, cultivar and season variation, and independent regional validation. High accuracy on curated images is not proof of real-world competence.

## 8. Integration boundary

This knowledge base does **not** authorize training or runtime activation. Dr.Plant's existing Phase 0 data and morphology gates remain independent prerequisites. The knowledge layer can be built and tested without touching model weights or changing the runtime. Any later model integration requires a separate evidence-backed decision and the existing safety/validation gates.

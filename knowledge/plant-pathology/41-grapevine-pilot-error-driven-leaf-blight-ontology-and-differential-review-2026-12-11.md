# 41 — Grapevine pilot error-driven Leaf Blight ontology and differential review (2026-12-11)

**Purpose:** explain the grapevine pilot's complete top-1 failure on the source “Leaf Blight” class and refine the knowledge boundary. This is knowledge-only; no training, model/runtime/code/weights or integration changed.

## 1. Pilot result and error pattern

GVLiD pilot v1:
- 20 cases; top-1 match **11/20 (55%)**, top-3 **14/20 (70%)**, macro F1≈0.497.
- Per-class top-1: Black Rot 4/5; Esca 4/5; Healthy 3/5; **Leaf Blight 0/5**.
- Four of five Leaf Blight references were called Healthy and one Esca. The Healthy category was over-predicted (8 top-1 guesses vs five references).
- Direct review of the five Leaf Blight case images shows several field-scene leaves without a clear, distinctive lesion at the presented scale. This is a visual observation, not proof that expert reference labels are wrong.

## 2. Audit the GVLiD source label before assuming a pathogen

The 2026 Scientific Data paper (Gayakwad et al., DOI 10.1038/s41597-026-07431-9) describes:
- 3,477 images from 34 vineyards in Tasgaon/Sangli, Maharashtra, India, collected July–November 2023; both upper and lower leaf surfaces photographed.
- A dual in-situ vineyard and ex-situ neutral-grey-board acquisition strategy.
- Primary labels prepared by one highly experienced viticulture expert; inter-/intra-rater agreement was gauged on a subset (reported κ 0.86–0.92), but full dual annotation and case-specific laboratory confirmation are not reported.
- The annotation procedure focuses on lesion type (necrotic spots, rotting margins, melanose), lesion distribution (interveinal vs marginal), secondary symptoms (chlorosis, pustules, blight patterns) and expert notes.
- The paper does **not** define the “Leaf Blight” folder as a specific pathogen/pathovar in the described annotation method. It is therefore an expert visual category/syndrome, not a confirmed causal organism.
- The paper's claim of “balanced classes” is inconsistent with the published counts in the public mirror (Black Rot 808, Esca 888, Healthy 1,109, Leaf Blight 672). Dataset metadata also has known date/class-count discrepancies and at least one metadata disease field/folder-label mismatch, documented in dossier 27.

**Interpretation:** the 0/5 Leaf Blight top-1 result is a real failure to match the source visual category in this pilot, but it cannot be converted into “the assistant failed to identify pathogen X,” because the source label is not pathogen-specific and several images lack an obvious signature at the image scale.

## 3. Differential features that are well-supported

### Black Rot — *Guignardia bidwellii* (syn. *Phyllosticta ampelicida*)
- Virginia Tech and Penn State extension guides describe early leaf lesions as small, circular cream/tan spots (roughly 2–10 mm), becoming reddish-brown; black pycnidia appear within the lesion, often in a loose ring inside a darker border.
- Young leaves are most susceptible shortly after unfolding. Lesions on petioles/shoots can become elongated and depressed; fruit symptoms and mummification are stronger supporting evidence at vine level.
- The pilot recognized 4/5 source Black Rot cases top-1; this does not imply all lesions were pathogen-confirmed.

### Esca / grapevine trunk disease complex
- INRAE Ephytia describes slow-form foliar symptoms as variable yellow/red discoloration according to cultivar, with interveinal necrotic digitations creating a tabby/tiger-stripe appearance; severe leaves dry and detach.
- The apoplectic form may cause sudden wilting/drying of a vine or one arm. The Plant Disease trunk-disease review notes the tiger-stripe pattern often surrounds dry/light/red-brown necrotic tissue, with narrow red or yellow blotches; red coloration is normally absent in white cultivars.
- Esca is a trunk-disease complex with variable foliar expression; a single leaf image may not show trunk/wood context. The pilot recognized 4/5 source Esca cases top-1.

### Grapevine Leaf Blight / Isariopsis leaf spot — *Pseudocercospora vitis* (a recognized disease, not assumed to be the GVLiD label)
- Michigan State University’s Grape IPM scouting guide describes leaf blight/Isariopsis leaf spot as light-to-dark brown, round-to-irregular leaf spots (about 2–15 mm), with diffuse yellow or sharp purplish margins. Lesions can coalesce, making affected tissue dark and brittle; the disease often appears late in season and may cause defoliation in wet years.
- This is a useful differential candidate, but the GVLiD paper does not explicitly state that its “Leaf Blight” folder is *Pseudocercospora vitis*. **Do not equate the dataset folder with this organism without source-specific evidence.**

### Healthy leaf
- A “healthy” class is not simply any green leaf: cultivar, leaf age, lighting, nutrient status, season and image background alter apparent color/texture. Whole-vine context and absence of lesion/sign patterns matter.
- When a field-scene image is broad, blurred, shadowed or lacks a clear lesion, ask for a close-up of the affected leaf surfaces and state uncertainty rather than forcing a disease label.

## 4. Revised grapevine image reasoning sequence

1. Identify the image unit: individual leaf, cluster of leaves, vine canopy, or trunk/arm context. The GVLiD pilot includes field scenes, not only isolated leaves.
2. Look for lesion geometry and signs: Black Rot's discrete circular tan lesions with black pycnidia; a leaf-blight syndrome's brown spots with yellow/purple margins; Esca's interveinal/tiger-stripe discoloration and necrosis.
3. Compare cultivar and leaf stage: red/yellow Esca patterns depend on cultivar; young leaf age affects Black Rot susceptibility; late-season senescence can mimic blight.
4. Use both surfaces and supporting organs when available: petiole/shoot lesions, berries, trunk/wood symptoms, canopy distribution and timing.
5. Keep “Leaf Blight” at syndrome/category level unless a causal agent is supported by microscopy, culture, molecular test or reliable expert case notes.
6. If the image has no visible signature or is too wide/blurred, abstain and request a close-up rather than infer the folder label.

## 5. Pilot interpretation addendum

The source category Leaf Blight was the principal error class (0/5 top-1, 1/5 top-3). The source paper's taxonomy and image-level limits plausibly contribute to ambiguity, but they do not erase the low score. The pack is semi-blind, India-specific, expert visual-label matched and unlocked; it is not a Gold test or Syrian/Mediterranean validation. No retest has been run after this knowledge update.

## Sources read
- Gayakwad et al. (2026), GVLiD Scientific Data descriptor, DOI 10.1038/s41597-026-07431-9: https://www.nature.com/articles/s41597-026-07431-9
- GVLiD Mendeley Data v5, DOI 10.17632/wkymf8bhcg.5, CC BY 4.0: https://data.mendeley.com/datasets/wkymf8bhcg/5
- Project AgML/Hugging Face GVLiD mirror and metadata discrepancy notes: https://huggingface.co/datasets/Project-AgML/gvlid_grapevine_leaf_disease
- Virginia Tech, Online Guide to Grapevine Diseases — Black Rot: https://www.arec.vaes.vt.edu/content/dam/arec_vaes_vt_edu/alson-h-smith/grapes/pathology/extension/factsheets/black-rot.pdf
- Penn State Extension, Grape Disease — Black Rot (updated April 2026): https://extension.psu.edu/grape-disease-black-rot
- INRAE Ephytia, Grapevine Esca main symptoms: https://ephytia.inrae.fr/en/C/6969/Grapevine-Main-symptoms
- Plant Disease review (2018), Managing Grapevine Trunk Diseases With Respect to Etiology and Epidemiology: https://apsjournals.apsnet.org/doi/full/10.1094/PDIS-04-17-0512-FE
- Michigan State University, A Pocket Guide for Grape IPM Scouting — Leaf blight or Isariopsis leaf spot, *Pseudocercospora vitis*: https://www.canr.msu.edu/grapes/uploads/files/GrapeGuide-PDF-final2020.pdf

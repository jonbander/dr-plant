# 37 — Citrus pilot error-driven diagnostic ontology and differential closure (2026-12-11)

**Purpose:** use the citrus pilot's low top-1 match (40%; macro F1≈0.399) to refine the knowledge reference and expose source-label limitations. This is a knowledge-only update; no training, model, runtime, code, weights or integration changed.

## 1. First audit the reference label ontology

The source paper for the 1,354-image lemon dataset (Siam et al., *Data in Brief* 58, 111244; DOI 10.1016/j.dib.2024.111244; https://pmc.ncbi.nlm.nih.gov/articles/PMC11732584/) says images were collected from lemon orchards in Charpolisha, Jamalpur, Bangladesh, under agricultural-expert supervision and assigned to nine predefined visual classes. It explicitly states that **citrus canker and bacterial blight look very similar and their labeling was difficult**.

The paper's Table 1 definitions are not all etiologically specific:
- **Citrus Canker:** attributed broadly to “Xanthomonas”; pathovar and case-specific lab confirmation are not given.
- **Bacterial Blight:** attributed to *Xanthomonas axonopodis* without pathovar-specific evidence. EPPO's XANTCI datasheet lists *X. axonopodis* pv. *citri* among historical synonyms for *X. citri* pv. *citri*. The source labels may therefore overlap taxonomically; this is a possibility, not a conclusion that every pair of labels is identical. The source paper itself warns of visual similarity and difficult labeling.
- **Curl Virus:** the source description itself includes curling caused by virus, irrigation, temperature, leafminer, mealybugs, aphids and whiteflies. This is a leaf-curl syndrome label, not a virus-confirmed class.
- **Deficiency Leaf:** an umbrella class referencing iron, magnesium, zinc and nitrogen rather than a nutrient-specific diagnosis.
- **Dry Leaf:** the table definition describes naturally or artificially dried leaves used in tea/culinary products. It is not a pathogen-specific disease category and is semantically weak for a pathology benchmark.
- **Spider Mites:** generic yellowing/speckling/stippling/webbing symptoms; no mite species or specimen confirmation.
- **Sooty Mould:** black surface coating associated with honeydew-producing pests; the coating is a visible sign and not itself the primary cause of the underlying pest infestation.
- **Anthracnose:** the table describes tan circular flattened spots with a purple margin, but the paper does not report case-specific fungal isolation or molecular confirmation.

The paper's Table 2 class counts match the directly audited original archive: Anthracnose 100, Bacterial Blight 105, Citrus Canker 178, Curl Virus 115, Deficiency Leaf 193, Dry Leaf 186, Healthy Leaf 210, Sooty Mould 153, Spider Mites 114. The correction is recorded in dossier 30.

## 2. Evidence-based visual differential

### Citrus Canker — *Xanthomonas citri* pv. *citri*
- EPPO describes early leaf lesions as pin-point oily/water-soaked spots first visible on the lower surface; later slightly raised blister-like eruptions occur on both surfaces, the epidermis ruptures, and lesions become erumpent, spongy or corky, tan-brown and rough, often with a crater-like centre and yellow halo.
- UF/IFAS likewise describes raised rough lesions on young leaves and fruit.
- A single round brown spot or yellow halo alone is insufficient. Causal identification requires appropriate plant-health/laboratory testing; EPPO PM 7/44 provides detection methods. Do not make a quarantine-pathogen claim from an image alone.

### Citrus Anthracnose — *Colletotrichum* spp.
- USDA/IDTools Citrus Diseases describes foliar spots as circular, flat, light tan with a prominent purple margin; later black flecks (fungal fruiting bodies) may appear.
- The same source describes anthracnose as a primary colonizer of injured and senescent tissue, spreading via rain splash/dew. Spider-mite or environmental injury can predispose tissue to colonization.
- UC IPM also lists twig dieback, premature leaf drop, dark fruit staining and postharvest decay. This supports treating a leaf spot label cautiously: the visible symptom may be secondary colonization of stressed tissue.
- Black flecks alone do not establish species; microscopy/culture or molecular confirmation is needed for pathogen-specific claims.

### Nutrient deficiency patterns — not one generic yellow class
UF/IFAS CH142 gives leaf-age and vein-pattern clues:
- **Nitrogen:** whole-tree light green/yellow foliage without a distinctive pattern; senescing leaves may become yellow-bronze.
- **Magnesium:** yellow blotch near the leaf base between midrib and edge; as it expands, a green inverted-V area remains along the midrib toward the tip/base.
- **Manganese:** dark-green bands along midrib/main veins with light-green interveinal areas, producing mottling; may progress to yellow-bronze.
- **Zinc:** yellow interveinal blotches with green veins; severe cases have small leaves and narrow pointed terminal leaves.
- **Iron:** starts on new foliage, veins remain slightly darker than interveinal tissue; severe new leaves become ivory/yellow and smaller.
- Deficiencies can co-occur and may be confused with herbicide/fungicide injury, physiological disorders, flooding or other stress. Nutrient identity needs soil/tissue analysis and context; image-only naming of a specific element is not warranted.

### HLB vs nutrient deficiency
A 2021 Heliyon diagnostic review describes HLB blotchy mottle as often asymmetric across the midrib, whereas nutrient-related patterns tend to be more symmetric; however, the article explicitly warns that these visual symptoms are not definitive. Vein corking or yellow veins alone are not diagnostic. HLB requires appropriate plant-health testing and whole-canopy context.

### Spider mites — generic source class
UF/IFAS CH179/CG002 distinguishes several citrus mite species and warns that visual injury overlaps:
- Citrus red mite feeding can produce light-colored etched/silvery stippling on the upper leaf surface, with mesophyll collapse under stress.
- Texas citrus mite injury can look similar; eggs are often along midrib/lateral veins on the upper surface.
- Six-spotted mite colonies may occur along the petiole/midrib/lateral veins on the lower surface, often with webbing.
- Citrus rust mites are a separate mite group; their leaf injury may include dull/bronze or yellow patches and necrotic spots.
- A generic “Spider Mites” image label cannot identify species. Inspect both surfaces with magnification and confirm the mite/eggs when species-level claims matter.

### Sooty mould and leafminer-like signs
- Sooty mould is a superficial black coating associated with honeydew from aphids, whiteflies or similar pests. Look for sticky honeydew and the underlying pest; do not label the mould as the primary pathogen.
- Citrus leafminer creates serpentine mines in young flush, often with a visible frass trail and leaf distortion/curl. That pattern differs from a raised corky canker lesion and from broad interveinal chlorosis. Leafminer was not one of the nine source categories, so an out-of-set differential should remain allowed.

## 3. Error interpretation from the 20-case pilot

- Top-1 source-label match: 8/20 (40%); top-3: 12/20 (60%); macro F1≈0.399.
- No top-1 matches occurred for Citrus Canker, Deficiency Leaf or Spider Mites (0/2 each); Bacterial Blight was 1/3.
- Deficiency Leaf was over-predicted despite zero reference matches in its two sampled cases.
- One case was called Citrus Leafminer (outside the source categories) while its reference label was Curl Virus, which was present at top-2. This may be a valid open-set visual hypothesis or a reference-label ambiguity; it does not prove the source label is wrong.
- The source paper's own ontology limitations—especially Canker/Bacterial Blight similarity and the broad Curl Virus/Dry Leaf/Deficiency labels—mean this score is a match to expert-assisted visual folder labels, not confirmed causal diagnosis. The low result still demonstrates weak source-category recognition and should not be dismissed.

## 4. Revised diagnostic sequence for lemon leaf images

1. Establish host, cultivar if known, leaf age/flush and whether symptoms are on new or mature leaves.
2. Compare local lesions against whole-leaf/whole-canopy patterns: raised/corky hyperplasia vs diffuse chlorosis, interveinal patterns or senescence.
3. Inspect both leaf surfaces with magnification: canker's early oily lower-surface spots, mite colonies/eggs/webbing, sooty coating/honeydew, leafminer tunnels/frass.
4. Separate **symptom** (chlorosis, necrosis, curl) from **sign** (fungal fruiting bodies, mites/eggs, honeydew, mines).
5. For nutrient suspicion, compare vein pattern and leaf age, then request tissue/soil analysis; do not choose a specific nutrient from color alone.
6. For Xanthomonas, virus, HLB or species-level pest claims, seek the relevant lab/microscopy test. Abstain from causal certainty when evidence is image-only.

## Sources read and synthesized
- Siam et al., lemon dataset class definitions and collection methods, *Data in Brief* 58 (2024), DOI 10.1016/j.dib.2024.111244: https://pmc.ncbi.nlm.nih.gov/articles/PMC11732584/
- UF/IFAS, A Guide to Citrus Disease Identification (CH159): https://ask.ifas.ufl.edu/publication/CH159
- EPPO Datasheet, *Xanthomonas citri* pv. *citri* (XANTCI): https://gd.eppo.int/taxon/XANTCI/download/datasheet_pdf
- UF/IFAS, A Guide to Citrus Nutritional Deficiency and Toxicity Identification (CH142): https://ask.ifas.ufl.edu/publication/CH142
- UF/IFAS, A Guide to Citrus Mite Identification (CH179): https://ask.ifas.ufl.edu/publication/CH179
- UF/IFAS, 2026–2029 Florida Citrus Production Guide: Rust Mites, Spider Mites and Other Phytophagous Mites (CG002): https://ask.ifas.ufl.edu/publication/CG002
- USDA/IDTools, Citrus Diseases — Anthracnose: https://idtools.org/citrus_diseases/index.cfm?packageID=2&entityID=163
- UC IPM, Citrus Anthracnose: https://ipm.ucanr.edu/agriculture/citrus/anthracnose/
- UC IPM, Citrus Leafminer: https://ipm.ucanr.edu/home-and-landscape/citrus-leafminer/
- Tipu et al. (2021), Identification of citrus greening based on visual symptoms: A grower's diagnostic toolkit, *Heliyon* 7(11):e08387: https://pmc.ncbi.nlm.nih.gov/articles/PMC8605348/

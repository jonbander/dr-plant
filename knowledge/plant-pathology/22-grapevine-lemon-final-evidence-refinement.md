# 22 — Grapevine and lemon final evidence refinement: French field phenology, field-image limits, citrus canker confirmation and nutrient mimics

**Status:** knowledge-only addendum after dossiers 20–21. No code, model, labels, runtime, training or weights changed.  
**Purpose:** resolve the most important remaining evidence weaknesses in grapevine and lemon before moving to walnut and olive.  
**Reading standard:** full indexed article text was read where stated; abstract-only sources remain explicitly marked.

## A. Grapevine

### A1. French field evidence for Erysiphe necator: leaf age is a major confounder

A French INRA study sampled Cabernet Sauvignon and Merlot shoots from two experimental vineyards near Bordeaux (Cadaujac and Latresne). The vines were 7–12 years old, with fungicide protection against natural powdery/downy mildew infection; shoots were sampled at several dates during vegetative growth, then leaves were assayed under controlled laboratory conditions. Thus this is field-origin plant material plus laboratory bioassay, not a natural disease-incidence survey.

The study found that young, expanding leaves were more susceptible, with higher infection efficiency, colony growth and sporulation. Susceptibility declined as leaves matured and shifted from sink to source physiology. The authors linked this to leaf developmental position/age, extension rate, water content and sugar status. In the sampled field shoots, only a small number of leaves per shoot were potentially highly susceptible at a given time; the exact leaf-position peaks differed between Cabernet Sauvignon and Merlot. The practical diagnostic implication is important: a symptom-free mature leaf does not establish whole-vine resistance, and comparisons between cultivars or dates must control for leaf age and shoot position.

**Boundary:** the bioassays used leaves collected from Bordeaux vineyards but inoculated/assessed under controlled conditions. It does not establish a universal French infection calendar or local Syrian cultivar thresholds.

### A2. Resistance phenotyping is not the same as a field diagnosis

A 2022 review of grapevine resistance phenotyping for E. necator and Plasmopara viticola compared vineyard, greenhouse and in-vitro/detached-leaf methods. The methods use different endpoints: incidence, severity, spore/conidia counts, hyphal growth, necrosis and AUDPC. The paper documents substantial protocol variation in leaf age, inoculum, temperature, humidity, timing and scoring scale. It supports two rules:
1. A resistance score from a leaf-disk or greenhouse assay cannot be read as field immunity.
2. Scores from different studies cannot be compared unless the leaf stage, inoculum, environment, timing and scale are aligned.

This helps interpret cultivar-resistance literature but does not provide a phone-photo disease label.

### A3. New Portuguese field-image collection: useful visual reference, not expert-confirmed gold data

A 2026 dataset paper describes 5,267 grapevine leaf images collected during the 2024–2025 seasons from four vineyard locations in northern Portugal. It contains 1,122 healthy, 1,006 downy mildew, 1,126 powdery mildew, 1,000 Esca-complex and 1,013 erineum-mite images. Images were captured in situ under natural light with a smartphone. Three healthy-leaf cultivars are named (Loureiro, Viosinho, Malvasia Fina); cultivar assignment for symptomatic images was often not reliable.

The authors explicitly state that disease annotation relied on visible symptoms **without laboratory confirmation**. They also note:
- only three cultivars are represented in a balanced way;
- disease classes are unevenly distributed by location and acquisition date;
- leaves were usually framed fully visible, so canopy occlusion is underrepresented;
- leaf age, canopy position and contemporaneous environmental conditions were not recorded;
- some leaves had overlapping symptoms, including minor erineum mite signs on another target class;
- pesticide exposure may have altered symptoms;
- there are no temporal sequences or segmentation masks.

**Knowledge use:** this is a valuable real-vineyard visual reference and a source of realistic symptom variation, but labels must be stored as symptom-observed / reference-only unless independently confirmed. Do not describe it as a laboratory-confirmed disease dataset or as evidence of field diagnostic accuracy.

### A4. Grapevine closure decision

- E. necator disease cycle and broad differential: strong literature coverage; French leaf-age evidence now added. Keep at L3 provisional, not field-validated.
- C. vitis: paired-surface phenotype is well described; species confirmation still needs mites/specimens and microscopy. European cultivar/season series remain thin.
- Thrips: crop-associated taxa and damage timing are supported, but leaf injury is non-specific and species-level diagnosis requires specimens. A photographed silver scar cannot distinguish D. reuteri, F. occidentalis, R. syriacus or other causes.
- The Portuguese dataset is visual symptom-labelled, not expert/lab confirmed; use as a reference atlas only with that caveat.

## B. Lemon and citrus

### B1. Citrus canker: the visual pattern is suggestive; official confirmation is laboratory-based

EPPO PM 7/44 (2), revised and approved in January 2023 and published March 2023, is the current cited EPPO diagnostic standard in this review for Xanthomonas citri pv. citri and X. citri pv. aurantifolii. It describes citrus canker diagnostic methods and notes that atypical flat or blister-like lesions can occur, including on late-infected fruit or some resistant cultivars.

Typical canker lesions begin as oily/water-soaked spots, then become raised pustules/blisters, followed by ruptured epidermis and rough, corky, sometimes crater-like lesions. Yellow halos may or may not be present. On twigs, raised corky lesions may have oily/water-soaked margins; on fruit, raised margins and a sunken centre are common. EPPO specifically lists citrus scab (Elsinoë fawcettii), Pseudocercospora angolensis and other fungal diseases as possible confusions. Young leaves are more susceptible.

The 2020 genomic-driven assay study (full indexed text) illustrates why appearance or an isolated broad PCR result is not enough. A qPCR assay targeting XAC1051 achieved reported 100% inclusivity and 97.2% exclusivity in the tested panel; the conventional PCR was reported as 100% for both in that study's panel. X. citri pv. cajani was the notable non-target reacting in qPCR. A plant 5.8S rDNA internal control was included to detect extraction/amplification failure. These performance figures are assay- and panel-specific, not a universal guarantee. The study notes high-Ct non-repeatable signals and the need for cautious interpretation.

A 2019 multiplex PCR paper also shows that several Xanthomonas taxa/pathotypes can cause citrus canker-like or bacterial-spot syndromes and require molecular discrimination. The minimum concentrations detected in infected-leaf exudate varied by target (about 1.5 × 10^4 CFU/mL for XccA and Xacm, and 1.5 × 10^5 CFU/mL for XauB/XauC in that study). This reinforces that pathogen/pathovar identification is a lab task.

**Diagnostic rule:** if canker is suspected, record it as suspected and seek an official plant-health laboratory / competent authority. Do not make a definitive canker diagnosis or recommend destructive/quarantine action from a phone image.

### B2. Citrus scab versus canker

Citrus scab can produce raised, wart-like, corky or irregular lesions and severe leaf distortion. The visual overlap with canker is substantial, particularly on young leaves and fruit. EPPO's citrus inspection standard describes E. fawcettii scabs as typically irregular, warty and deeply fissured, whereas E. australis scabs tend to be larger, smoother and more circular. These are tendencies from fruit inspection, not a complete leaf-only key. EPPO notes that no international standard is available for detection/identification of Elsinoë species on citrus fruit in the cited inspection protocol, although published diagnostic methods exist.

**Rule:** use lesion topography and host/tissue pattern to form a differential, not species certainty. Microscopy/culture and molecular identification are needed for a confident etiological label.

### B3. Greasy spot: retain syndrome-level uncertainty in Mediterranean cases

The full-text Spain/Panama study remains the strongest direct evidence reviewed. It surveyed symptomatic citrus from 2001–2013 and selected 38 Mycosphaerellaceae isolates from a larger collection. Panama isolates were assigned to the Z. citri-griseum complex; Spanish isolates were identified as Amycosphaerella africana. In pathogenicity experiments, Panama isolates produced typical symptoms on Valencia sweet orange and the pathogen was reisolated. Spanish A. africana isolates did not reproduce the symptoms on the tested Ortanique tangor.

The canonical Z. citri-griseum life cycle involves pseudothecia/ascospores associated with decomposing leaf litter, wetting/drying and a long incubation period; symptoms can appear months after infection. But this canonical biology must not be transferred automatically to every Mediterranean greasy-spot-like syndrome. The Sicilian study's abstract also reported that Z. citri-griseum did not explain the sampled symptoms.

**Rule:** keep the label “greasy-spot-like syndrome — causal agent unresolved” for unconfirmed Mediterranean cases.

### B4. Citrus leaf miner: flush stage is more informative than a fixed calendar

The Valencia 1996–1999 field study is available here at abstract level only. It followed seasonal flushing and P. citrella populations in mature citrus, supporting the importance of matching pest observations to the presence of tender flush. A full-text 2021 study from Pakistan on Kinnow mandarin found infestation across spring, summer and autumn flushes and a relationship with temperature/developmental degree days, but it is not Mediterranean lemon evidence. Do not transfer its exact heat-unit thresholds or leaf-size observations to Mediterranean lemons.

**Rule:** a serpentine mine with a larva/frass line on a tender expanding leaf is a strong field clue for P. citrella; document flush age and mine progression. It does not diagnose secondary infection, and the absence of mines on mature leaves does not exclude a past flush infestation.

### B5. Nutrient deficiencies and abiotic mimics: color-only diagnosis is unsafe

A French Corsican citrus rootstock experiment compared nutrient deprivation in 108 plants across several genotypes under greenhouse conditions. It used foliar mineral analysis and found genotype-dependent responses. A separate citrus Mg-deficiency experiment found interveinal chlorosis, vein enlargement/corkiness and physiological effects, especially in middle and lower leaves rather than upper leaves. These are useful pattern clues, not orchard-level thresholds.

A 2025 citrus leaf sufficiency-range study from southern Brazil explicitly reports region-specific leaf nutrient ranges. It demonstrates why numerical thresholds cannot simply be copied to Syria or the Mediterranean: soil, rootstock, cultivar, leaf age, sampling season and yield context matter.

**Rule:** a nutrient deficiency remains suspected from symptoms until supported by correctly sampled leaf analysis and soil/water/rootstock context. Record whether chlorosis is interveinal, uniform, marginal or vein-associated; note leaf age and position. Do not classify every yellow lemon leaf as N, Mg, Fe, Zn or Mn deficiency from color alone.

## C. Updated diagnostic boundaries and status

| Topic | Evidence now | Provisional level | Still needed for closure |
|---|---|---:|---|
| E. necator | Full review + French Bordeaux leaf-age bioassay + Hungarian genotype study | L3 | Blind differential cases; cultivar/season evidence from French/ Mediterranean field cohorts |
| C. vitis | Paired-side phenotype + mite morphology paper abstract + field image reference with symptom-only labels | L2–L3 | Specimen-confirmed European cases and seasonal/cultivar field series |
| Grapevine thrips | European review + southern-European D. reuteri note + EFSA R. syriacus assessment | L2 | Specimen-linked local damage and species-specific diagnostic key |
| Citrus canker | EPPO PM 7/44 (2) 2023 + molecular assay studies | L3 for differential, lab-confirmation boundary | Current official local surveillance; lab-confirmed regional cases |
| Citrus scab | EPPO inspection standard + symptom overlap evidence | L2 | Stronger leaf-focused Elsinoë species/pathogenicity series |
| Citrus greasy-spot-like syndrome | Spain/Panama full-text pathogenicity study + Sicily abstract | L3 provisional | Cause of Mediterranean cases remains unresolved |
| P. citrella | Valencia field study abstract + non-Mediterranean full-text flush study | L2 | Full Mediterranean seasonal lemon field series |
| Citrus nutrient mimics | Corsica rootstock experiment + Mg study + regional nutrient-range comparison | L2 | Local leaf-analysis reference ranges and paired field cases |

## D. Decision before moving on

Grapevine and lemon now have substantially improved reference coverage, but they are **not field-validated** and a few species-level questions remain open. The knowledge phase can move to walnut and olive only if we preserve these unresolved flags and do not claim expert diagnostic closure. After walnut and olive dossiers, run one cross-crop audit and blind differential case set across all four crops.

No model/training/code change is authorized or performed.

## E. Sources read

1. Calonnec et al. (2018), “Pathogenicity Traits Correlate With the Susceptible Vitis vinifera Leaf Physiology Transition in the Biotroph Fungus Erysiphe necator: An Adaptation to Plant Ontogenic Resistance.” PMCID PMC6297386. Full indexed text read; two Bordeaux INRA vineyards, Cabernet Sauvignon and Merlot, field-collected shoots and laboratory bioassays. https://pmc.ncbi.nlm.nih.gov/articles/PMC6297386/
2. “Phenotyping for QTL identification: A case study of resistance to Plasmopara viticola and Erysiphe necator in grapevine” (2022). PMCID PMC9403010. Full indexed text read; compares vineyard, greenhouse and in-vitro phenotyping. https://pmc.ncbi.nlm.nih.gov/articles/PMC9403010/
3. “Dataset of RGB images of healthy grapevine leaves and with downy mildew, powdery mildew, Esca complex, and erineum mite symptoms” (2026). PMCID PMC13098524; DOI 10.5281/zenodo.17343473. Full indexed text read; 5,267 images from four northern Portuguese vineyard locations, symptom-only annotation without laboratory confirmation. https://pmc.ncbi.nlm.nih.gov/articles/PMC13098524/
4. EPPO Standard PM 7/44 (2) (2023), “Xanthomonas citri pv. citri and Xanthomonas citri pv. aurantifolii.” Official diagnostic standard, revised January 2023. https://doi.org/10.1111/epp.12913
5. “Development and comparative validation of genomic-driven PCR-based assays to detect Xanthomonas citri pv. citri in citrus plants” (2020). PMCID PMC7528614. Full indexed text read; XAC1051 PCR/qPCR, broad strain panel and internal plant control. https://pmc.ncbi.nlm.nih.gov/articles/PMC7528614/
6. “Detection and identification of Xanthomonas pathotypes associated with citrus diseases using comparative genomics and multiplex PCR” (2019). PMCID PMC6777491. Full indexed text read; pathotype discrimination and infected-leaf exudate sensitivity. https://pmc.ncbi.nlm.nih.gov/articles/PMC6777491/
7. Guarnaccia et al. (2017), “Characterization of Mycosphaerellaceae species associated with citrus greasy spot in Panama and Spain.” PMCID PMC5728561. Full indexed text read; 38 selected isolates and country-specific pathogenicity tests. https://pmc.ncbi.nlm.nih.gov/articles/PMC5728561/
8. “Environmental variables influence the developmental stages of the citrus leafminer, infestation level and mined leaves physiological response of Kinnow mandarin” (2021). PMCID PMC8032831. Full indexed text read; Pakistan only, not transferable as Mediterranean thresholds. https://pmc.ncbi.nlm.nih.gov/articles/PMC8032831/
9. “Nutrient Deficiency Tolerance in Citrus Is Dependent on Genotype or Ploidy Level” (2019). PMCID PMC6396732. Full indexed text read; Corsica greenhouse/rootstock experiment with foliar mineral analysis. https://pmc.ncbi.nlm.nih.gov/articles/PMC6396732/
10. “Magnesium-Deficiency Effects on Pigments, Photosynthesis and Photosynthetic Electron Transport of Leaves, and Nutrients of Leaf Blades and Veins in Citrus sinensis Seedlings” (2019). PMCID PMC6843125. Full text indexed, but detailed passage retrieval limited in this pass; symptom-position summary retained cautiously. https://pmc.ncbi.nlm.nih.gov/articles/PMC6843125/
11. “Proposal of Critical Nutrient Levels in Soil and Citrus Leaves Using the Boundary Line Method” (2025). PMCID PMC12197041. Full indexed text read; commercial Brazilian orange/tangerine orchards, region-specific ranges only. https://pmc.ncbi.nlm.nih.gov/articles/PMC12197041/
12. EPPO Standard PM 3/90 (1) (2020), “Inspection of citrus fruits consignments.” Official symptom and sampling reference for citrus canker, Elsinoë scab and greasy-spot fruit symptoms. https://doi.org/10.1111/epp.12684

**Canonical ownership:** this addendum owns the new French grapevine ontogenic-resistance evidence, field-image dataset caveats, citrus canker lab-confirmation boundary, citrus nutrient-mimic limits and updated closure decision. Dossiers 20 and 21 remain the detailed first-pass topic files.

# 42 — Walnut core-disease blind-test readiness gap: Xaj vs Ophiognomonia and field-source qualification (2026-12-11)

**Purpose:** close the gap left by the 85% walnut pilot, which tested only four source categories and did not cover walnut's core foliar differential. This is knowledge/source qualification only; no training, model/runtime/code/weights or integration changed.

## 1. What the walnut pilot did not test

The Halabja–Hawraman 20-case pilot classes were *Eriophyes tristriatus*, Healthy, *Macrophomina phaseolina* (visual necrosis/charcoal-rot category) and *Stephanitis pyri*. The 85% top-1 match is a strong result only for this narrow visual category set. It provides no performance evidence for:
- **Walnut blight / Xaj** — *Xanthomonas arboricola* pv. *juglandis*.
- **Walnut brown leaf spot / anthracnose** — *Ophiognomonia leptostyla* (synonymy and local pathogen prevalence require source-level validation).
- Other fungal leaf necrosis, senescence, drought/heat, nutrient stress and co-infection.

## 2. Xaj — symptom pattern and confirmation boundary

### Field symptom pattern
- CDFA's 2024 California Pest Rating proposal describes infection points as translucent, water-soaked areas that develop into brown to blackish, greasy necrotic tissue; lesions begin circular and often expand into angular spots, commonly surrounded by a yellow-green halo. Xaj affects soft green tissues (leaves, shoots, rachis, petioles, buds, flowers/catkins and nuts).
- Kim et al. (2021), Korean field study, describes small irregular brown leaf spots coalescing into necrotic areas and brown/black lesions with green-yellow chlorotic halos; later lesions can spread over the leaf. They isolated Xaj, identified it with biochemical/molecular methods, performed pathogenicity assays and re-isolated the bacterium to fulfill Koch's postulates.
- Young tissue, rain/wetness and the orchard phenology are important epidemiological context; a halo or irregular spot alone is not species-specific.

### Differential caution
- Xaj and fungal anthracnose can co-occur; the Korean study reports that combined inoculation of Xaj and *Colletotrichum gloeosporioides* produced more severe fruit symptoms than either alone.
- A bacterial blight label from an image folder is not equivalent to Xaj confirmation. For causal assignment, use culture, pathovar-specific PCR or validated plant-health laboratory evidence.

## 3. Ophiognomonia leptostyla — symptom pattern and why leaf images alone are limited

### Symptom pattern
- Wei et al. (2025), Xinjiang brown-spot severity study, describes early near-circular or irregular small spots with gray-brown centers and dark yellow-green to purplish-brown edges; diseased leaves tend to drop prematurely. Mid-stage lesions may become elongated/irregular, slightly sunken and dark brown, with longitudinal cracks; late lesions coalesce into large scorched necrotic areas with yellow/golden zones and small black conidiomata/conidia.
- Yang et al. (2022), Sichuan morpho-molecular study, describes *O. leptostyla* acervuli developing under the leaf epidermis, rupturing when mature and dark brown to black. It performed pathogenicity tests and reisolation.
- The Sichuan study is especially important for differential reasoning: **four fungal species** (*O. leptostyla*, *Periconia byssoides*, *Sphaerulina juglandina* and *Cladosporium tenuissimum*) all caused chlorotic spots followed by brown necrotic lesions on inoculated walnut leaves; other fungi also produced leaf necrosis. Therefore, similar visible necrosis does not prove *O. leptostyla*.

## 4. Candidate field image datasets — status

### A. 2025 Xinjiang *O. leptostyla* severity set (Wei et al.)
- 5,120 images, four severity levels (Healthy/Level 0, mild, moderate, severe), orchard-collected leaves from three cultivars (Wen185, Xinxin2, Zha343) in Xinjiang.
- Two plant-protection specialists (>5 years walnut pathology expertise) standardized annotation; reported expert inter-rater Cohen's Kappa 0.71 on a subset of 100 and algorithm/expert consensus weighted Fleiss Kappa 0.77 on 512 images.
- Raw data statement: “will be made available by the authors, without undue reservation”; no public archive link or dataset-specific reuse license was found.
- **Candidate by author request**, not presently admitted to blind Gold set. The severity labels are not a multi-disease differential.

### B. 2026 Kashmir field-scale walnut pest/disease set
- 2,850 original farmer-field images: Anthracnose 950, Blight 920, Healthy 980. Article says duplicates/near-duplicates were removed and split stratified before augmentation; raw data “will be made available by the authors, without undue reservation.”
- The source's “Blight” class is not shown as pathovar-specific Xaj in the paper's class table; its figure represents leaves with small holes. Do **not** equate “Blight” with Xaj without author clarification, diagnostic method and license terms.
- **Author-request lead only**; no raw public download or dataset-specific license verified.

### C. 2022 Korean Xaj field study
- Provides field symptom images, isolate identification, biochemical/molecular confirmation, pathogenicity tests and re-isolation. The article is open access, but it does not provide a case-level downloadable image dataset.
- **Reference images for knowledge**, not a blind test set; images are from a published case and have been read.

### D. Public Halabja–Hawraman dataset (Mendeley v3)
- CC BY 4.0, natural outdoor orchard images, expert visual labels; covers mite, healthy, *Macrophomina* visual necrosis and lace bug only.
- 51 exact cross-class duplicate groups were excluded from the pilot pack. It does not cover Xaj or *O. leptostyla*.

### E. Publicly accessible Xaj field image dataset
- No clearly documented, openly licensed, case-level field image dataset with Xaj-specific expert/lab confirmation was identified in this search pass. This is a bounded search conclusion, not proof that none exists.

## 5. Walnut readiness decision

**A full-differential walnut blind Gold test is not ready yet.** The literature differential is consolidated at reference level, but accessible case-level field images with independently defensible Xaj and *O. leptostyla* labels are missing. The 2025 brown-spot severity set and 2026 Kashmir set are plausible author-request leads, but their raw-data access, license and label semantics must be verified first.

Do not fill the quota with generic web photos, lab/studio leaves, synthetic images or folder labels that imply pathogen identity. If author-request datasets become available, qualify source license, image provenance, tree/orchard grouping, lab/expert evidence, class semantics and duplicate leakage before any blind run. Use a separate custodian and new unseen cases.

## Sources read
- CDFA (2024), California Pest Rating Proposal: *Xanthomonas arboricola* pv. *juglandis* (Walnut blight): https://blogs.cdfa.ca.gov/Section3162/wp-content/uploads/2024/10/Xanthomonas-arboricola-pv.-juglandis.pdf
- Kim et al. (2021), Identification and Characterization of Xaj Causing Bacterial Blight of Walnuts in Korea, Plant Pathology Journal 37(2):137–151, DOI 10.5423/PPJ.OA.12.2020.0217: https://pmc.ncbi.nlm.nih.gov/articles/PMC8053845/
- Wei et al. (2025), Walnut leaf brown spot severity dataset, Frontiers in Plant Science 16:1641677, DOI 10.3389/fpls.2025.1641677: https://pmc.ncbi.nlm.nih.gov/articles/PMC12532251/
- Yang et al. (2022), Morphology and phylogeny of ascomycetes associated with walnut trees in Sichuan, Frontiers in Microbiology 13:1016548, DOI 10.3389/fmicb.2022.1016548: https://www.frontiersin.org/journals/microbiology/articles/10.3389/fmicb.2022.1016548/full
- 2026 Frontiers in Horticulture walnut field-scale dataset article, DOI 10.3389/fhort.2026.1833509: https://www.frontiersin.org/journals/horticulture/articles/10.3389/fhort.2026.1833509/full
- Halabja–Hawraman Mendeley dataset v3, DOI 10.17632/b67kf865yr.3, CC BY 4.0: https://data.mendeley.com/datasets/b67kf865yr

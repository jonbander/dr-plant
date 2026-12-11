# 38 — Olive pilot error-driven mite taxonomy and leaf-surface differential (2026-12-11)

**Purpose:** interpret the olive pilot's 45% top-1 match and macro F1≈0.422 through authoritative olive pathology and leaf anatomy. This is a knowledge-only update; no training, model, runtime, code, weights or integration changed.

## 1. The main pilot confusion: Healthy vs “Aculus olearius”

The 20-case pilot's reference set contained seven Healthy cases; only one was top-1 recognized. Five Healthy references were called *Aculus olearius*. Direct image review shows that several of these cases display a silvery/gray leaf surface with fine texture, plausibly the natural lower-surface anatomy rather than mite damage. This is a **hypothesis from the sample images**, not a proven causal explanation; leaf orientation was not documented per case.

### Natural olive leaf surface is a major visual confounder
- Koudounas et al. (2015), Frontiers in Plant Science, DOI 10.3389/fpls.2015.00633, reports that olive leaves have multicellular peltate non-glandular trichomes. Young leaves have trichomes on both surfaces; as the leaf expands, density decreases on the upper (adaxial) surface, so mature leaves are densely trichomed on the lower (abaxial) surface.
- A 2026 Frontiers leaf-anatomy study (DOI 10.3389/fpls.2026.1783046) likewise documents peltate scaly trichomes and a greater trichome diameter on the abaxial surface.
- Consequently, a detached leaf photographed without surface-orientation metadata can look naturally silver/gray on one side. **Silvery appearance alone must not be treated as a mite sign.**

## 2. Taxonomic caution: source label “Aculus olearius” may not be leaf-specific

Alshammari et al. (2022) reports that an agricultural engineer with subject-matter expertise assigned the three dataset classes (Healthy, *Aculus olearius*, Olive Peacock Spot), but no case-specific mite specimen or laboratory confirmation is stated.

A Benaki Phytopathological Institute review of eriophyid mites in Greek orchards (2013) reports:
- *Aculus olearius* in its Greek observations was found on inflorescences from flower-bud emergence to fruit set, causing browning/wilting of flowers and small fruits; the source says its distribution there was limited.
- Other olive eriophyids have documented leaf symptoms: *Ditrymacus athiasella* can cause leaf pitting, deformation and discoloration; yellow-white spots on the upper surface may correspond to swellings on the lower surface. *Oxycenus maxwelli* (UC IPM “olive mite”) feeds on upper surfaces of terminal leaves and, under heavy infestation, can cause spotted discoloration, distortion and silvering.
- *Aculops benakii* (olive yellow spot mite) lives under stellate hairs on the leaf underside and may cause yellow spots.

**Interpretation boundary:** the Greek regional report does not prove the Turkish dataset's labels are wrong; mite species distribution and symptoms can vary. It does, however, make the leaf-only *Aculus olearius* taxon assignment unverified without a specimen/microscopy. For visual reasoning, treat that source category as **“mite-associated leaf symptoms (source label: Aculus olearius)”**, not as a species-confirmed diagnosis.

## 3. Olive Peacock Spot — *Venturia oleaginea* (syn. *Spilocaea oleagina*)
- Frontiers 2022 updated review and PNW handbook (March 2026) describe initial circular brown-green spots, commonly on the upper surface; they develop olive-green, gray and dark-brown concentric rings, often with a yellow halo. Lesions can become velvety as conidia emerge and may coalesce.
- The lower surface may show dark streaking on the main vein; peltate trichomes can mask lesions on the rest of the lower lamina.
- Lesions are often more apparent in the lower canopy, with recurrent attacks causing defoliation. Wetness and moderate temperatures support infection; long latency can make season-of-observation misleading.
- A single dark spot or yellow halo is not pathognomonic. Look for the characteristic concentric-ring progression and whole-tree/leaf context.

## 4. Cercosporiosis — *Pseudocercospora cladosporioides* (important omitted class)
- The 2026 global review (Al-Nazer & Sghaier-Hammami, DOI 10.15835/nbha54415504) and UC IPM describe diffuse, irregular chlorotic or brown blotches on the upper surface, with lead-grey/grey-dark, sooty sporulation on the lower surface. The sporulation may be rubbed off as a smudgy residue.
- This lower-surface grey sporulation is the strongest visual distinction from peacock spot, whose lesions are more sharply circular/concentric and do not produce the same lead-grey layer.
- Microscopy can directly confirm sporulation; species-specific PCR/qPCR assays remain to be developed/validated according to the 2026 review. Long latency and humid canopy conditions matter.
- Cercosporiosis was not a class in the olive pilot; the result says nothing about recognition of this disease.

## 5. Revised olive-leaf differential sequence

1. **Determine surface orientation and leaf maturity.** Mature lower surfaces are naturally silvery due to peltate trichomes; do not score that alone as pest damage.
2. **Inspect both surfaces.** For peacock spot, search the upper surface for round lesions with concentric rings/yellow halo; lower surface may show main-vein streaks. For cercosporiosis, look for diffuse upper blotches and grey/lead-grey underside sporulation.
3. **Separate mite-associated syndrome from species attribution.** Check leaf pitting, deformation, yellow-white spots and corresponding underside swellings; examine buds/inflorescences if *Aculus olearius* is suspected; use magnification/microscopy to identify the mite.
4. **Check distribution and context.** Lower-canopy defoliation and wet-season history can support fungal leaf spot; localized leaf-side texture without canopy context is weak evidence.
5. **Keep non-pathogenic causes in the differential.** Drought/heat/salinity and seasonal aging can produce discoloration/necrosis; Xylella-associated decline is a separate vascular syndrome and scorch alone is not diagnostic.
6. **Do not claim organism confirmation from a detached leaf image.** Source label taxon, visual syndrome and confirmed organism are separate evidence levels.

## 6. Pilot interpretation addendum

- Olive pilot top-1 was 9/20 (45%), macro F1≈0.422; nominal top-3 was not informative because all three source labels were enumerated in each differential.
- Peacock Spot was the strongest source category (5/7 top-1). Healthy recognition was weak (1/7); five Healthy cases were predicted as the source “Aculus olearius” category.
- The natural silvery underside and uncertain leaf-side orientation plausibly contribute to Healthy/Aculus confusion. The source taxonomic assignment of *Aculus olearius* to leaf-only images is also not independently verified.
- The pack remains **Silver controlled-background visual-label matching only**, and **Reference-only for species-specific mite diagnosis**. It is unlocked development material; no retest has been run after this knowledge update.

## Sources read
- Koudounas et al. (2015), olive leaf non-glandular trichomes, Frontiers in Plant Science 6:633, DOI 10.3389/fpls.2015.00633: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2015.00633/full
- Fernández et al. (2024), Chemical and structural heterogeneity of olive leaves and their trichomes, Communications Biology 7:352, DOI 10.1038/s42003-024-06053-4: https://pmc.ncbi.nlm.nih.gov/articles/PMC10960044/
- 2026 Frontiers leaf anatomy study, DOI 10.3389/fpls.2026.1783046: https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1783046/full
- Benaki Phytopathological Institute (2013), Eriophyoids in Greek orchards and grapevine, Vol. 6, Issue 1, p. 11: https://bpi.gr/publications/Volume%206%2C%20Issue%201%2C%20January%202013/files/assets/basic-html/page11.html
- UC IPM, Olive Mite (*Oxycenus maxwelli*): https://ipm.ucanr.edu/agriculture/olive/olive-mite/
- Buonaurio et al. (2023), Olive leaf spot caused by *Venturia oleaginea*: an updated review, Frontiers in Plant Science 13:1061136, DOI 10.3389/fpls.2022.1061136: https://pmc.ncbi.nlm.nih.gov/articles/PMC9868462/
- UC IPM, Peacock Spot: https://ipm.ucanr.edu/agriculture/olive/peacock-spot/
- PNW Plant Disease Management Handbook, Olive Leaf Spot (Peacock Spot), revised March 2026: https://pnwhandbooks.org/node/31431/print
- UC IPM, Mycocentrospora/Cercosporiosis: https://ipm.ucanr.edu/agriculture/olive/mycocentrospora/
- Al-Nazer & Sghaier-Hammami (2026), Cercospora Leaf Spot of Olive caused by *Pseudocercospora cladosporioides*: a global review, DOI 10.15835/nbha54415504: https://notulaebotanicae.ro/index.php/nbha/article/download/15504/10283/80723

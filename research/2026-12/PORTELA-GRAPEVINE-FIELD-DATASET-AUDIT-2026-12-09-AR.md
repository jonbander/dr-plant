# Portela North Portugal grapevine dataset — audit 9 Dec 2026

## Decision
**High-priority field-data candidate; NO-GO for training and independent evaluation until label review and biological grouping are resolved.** The resized Zenodo archive was downloaded and verified against the publisher's MD5.

## Source and rights
- Zenodo version DOI: `10.5281/zenodo.17343474`.
- Dataset paper DOI: `10.1016/j.dib.2026.112743`.
- Zenodo record declares CC BY 4.0.
- Downloaded `Resized 1024 × 1024.zip`: 770,067,930 bytes, MD5 `5bbf77c467d471480c36c79f8b8cdf9d` — exact match.
- ZIP integrity test passed; it contains 5,267 JPEG files and no per-image CSV/JSON sidecar.

## Structural audit
| Class | Published/observed images |
|---|---:|
| Healthy | 1,122 |
| Downy Mildew | 1,006 |
| Powdery Mildew | 1,126 |
| Esca Complex | 1,000 |
| Erineum Mite | 1,013 |
| **Total** | **5,267** |

- All 5,267 images open; all are 1024×1024; no corrupt images found.
- 5,257 unique SHA-256 hashes; 10 exact duplicate groups with 10 extra copies.
- One exact duplicate group crosses labels: `Erineum Mite/IMG_20250827_151023.jpg` and `Healthy/IMG_20250827_151023_MalvasiaFina.jpg`. Quarantine pending expert review.
- One additional pHash candidate pair at Hamming distance 4, both Downy Mildew; keep grouped pending visual review.
- Total pHash review pairs: 11 (10 distance 0, one distance 4). No pair has been manually adjudicated yet.
- No EXIF metadata found in any of the 5,267 images.

## Dates and cultivar clues
- Filename timestamps parse to 17 dates from 2024-06-28 through 2025-10-23.
- Healthy filenames expose cultivar strings: Loureiro 494, Viosinho 223, Malvasia Fina 405 (1,122 total). Symptomatic filenames generally do not identify cultivar.
- Dates/classes are strongly uneven: 2024 folders contain only Downy Mildew and Healthy; later 2025 dates carry most Esca, Powdery Mildew and Erineum Mite. A random image split risks date/session leakage and class-date confounding.
- The paper says four vineyards, but the archive does not include per-image vineyard IDs, GPS, plant/tree/leaf IDs or a vineyard-to-date map. Filenames alone cannot reconstruct vineyard groups.

## Cross-source leakage check
SHA-256 comparison against current Dr.Plant grape sources found no exact image overlap with:
- GVLiD V5 original archive (3,477 images)
- FieldVitis V2 (555 images)
- ESCA Mendeley V1 manifest
- PlantDoc (2,579 images)

The same DCT pHash algorithm (Hamming ≤6) also found no cross-source near-duplicate pairs against GVLiD V5, FieldVitis V2 or PlantDoc. This is useful evidence that Portela adds new image content to the current local source pool, not proof that the labels or vineyard grouping are correct.

## Biological / annotation limitations
- The paper describes natural-light in-situ smartphone photos from four North Portugal vineyards and five classes.
- The dataset page states that labels are based on visible symptoms without laboratory confirmation. Treat labels as `reported` / symptom-based candidates, not `expert_confirmed` pathogen diagnoses.
- No per-image site, vine, cultivar (for symptomatic leaves), reviewer, adjudication or laboratory-confirmation table is present in the downloaded archive.
- Erineum Mite and Esca are particularly valuable for Dr.Plant's grape roadmap, but require plant-pathologist review and careful differential diagnosis.

## Recommended handling
1. Keep the archive and SHA manifest as a separate field source; do not merge it into GVLiD or ESCA.
2. Quarantine the cross-label exact duplicate pair and all 11 pHash candidate pairs until reviewed.
3. Ask authors for per-image vineyard/site IDs, plant IDs, acquisition metadata, cultivar where known, and label adjudication protocol.
4. Until those IDs arrive, do not claim vineyard-disjoint evaluation. Date-disjoint split can be explored only as a weaker provisional analysis after grouping duplicates and checking class support per date.
5. Do not start training before the project Phase 0 gate is formally closed.

## Audit files
- `portela-grape-v1-audit.json`
- `portela-grape-v1-manifest.csv`
- `portela-grape-v1-phash-manifest.csv`
- `portela-grape-v1-phash-report.json`
- `portela-grape-v1-phash-pairs.csv`

## Sources
- Zenodo dataset v1: https://zenodo.org/records/17343474 (CC BY 4.0; publisher MD5 and both archive sizes).
- Data in Brief paper: https://doi.org/10.1016/j.dib.2026.112743.
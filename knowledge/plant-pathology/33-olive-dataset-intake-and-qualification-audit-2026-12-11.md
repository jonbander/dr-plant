# 33 — Olive dataset intake and qualification audit (2026-12-11)

**Scope:** qualify publicly accessible olive-leaf datasets for a blind exploratory case set and document field, license and label-evidence boundaries. No model/runtime/code/weights/training or integration changed.

## A. Olive Leaf Image Dataset — Alshammari et al. / Kaggle / Khaos

### Source and labels
- Alshammari et al. (2022), *Olive Disease Classification Based on Vision Transformer and CNN Models*, DOI 10.1155/2022/3998193. The paper states that an agricultural engineer with subject-matter expertise categorized 3,400 leaves into three classes: Healthy, *Aculus olearius*, and Olive Peacock Spot.
- Kaggle dataset record: https://www.kaggle.com/datasets/habibulbasher01644/olive-leaf-image-dataset ; declares **CC0 Public Domain**.
- Khaos/UMA catalog record: https://khaos.uma.es/isidros-opendata/dataset/enfermedades-hoja-de-olivo ; also declares CC0.
- Original GitHub source: https://github.com/sinanuguz/CNN_olive_dataset ; the repository itself does not include a clear dataset license file, so reuse relies on the dataset-specific CC0 declarations from Kaggle/Khaos.
- Kaggle record describes collection in Denizli, Turkey during spring/summer. Direct inspection of the selected images shows detached leaves on a uniform light background, not in-situ canopy scenes. The source paper's engineer labels are visual; case-specific lab confirmation is not stated.

### Full archive audit
- 3,400 images, 800×600.
- Original class counts: Healthy 1,050; *Aculus olearius* 890; Olive Peacock Spot 1,460.
- SHA-256 scan: **84 exact duplicate groups** (78 pairs, 3 triplets, 2 quadruplets, 1 quintet); 94 excess copies; 178 file records involved. 24 groups cross the original train/test split; no duplicate group crosses class labels.
- All duplicate-group members were excluded from case selection, leaving 3,222 eligible unique image records. Counts after exclusion: Healthy 904; *Aculus olearius* 862; Peacock Spot 1,456.
- **Decision: Silver controlled-background morphology source.** Expert visual label evidence and CC0 license are documented, but tree/orchard grouping and laboratory confirmation are absent; duplicate split leakage existed in the original dataset.

## B. Other olive source leads and boundaries

### 2026 Springer multi-country dataset
Paper describes field datasets from Tunisia/Lebanon and refers to a public GitHub repository: https://github.com/optim762-prog/olive_leaf_diseases
- Repository was inspected; it contains code/notebooks but no raw image archive was located in the checked paths.
- Data availability and raw dataset license remain unresolved at file level.
- **Reference-only lead** pending actual images, source metadata and license.

### 2025 Al-Jouf farm dataset (Alrashdi et al.)
- Paper describes 784 field images from Al-Jouf farms, with classes including Healthy, *Aculus olearius*, peacock spot and leaf scab.
- A publicly downloadable raw image archive and dataset-specific reuse license were not found in this pass; no case-level expert/lab evidence was established.
- Article license does not automatically license the underlying image dataset.
- **Candidate by author request only; not admitted to a test pack.**

### 2026 MDPI/Kaggle 954-image source
- MDPI article describes 954 olive-leaf images collected in Edincik/Bandırma/Balıkesir, Turkey; source Kaggle page: https://www.kaggle.com/datasets/serhathoca/zeytin
- Images are reported as field-collected leaf samples but photographed in a controlled LED lightbox/white background; two source classes (healthy and peacock-eye disease).
- Kaggle dataset-specific license and expert/lab label method were not verified. **Reference-only; no images rehosted.**

### Roboflow Universe datasets
- HAhmedAI olive-s-leaf-diseases: https://universe.roboflow.com/hahmedai-whou6/olive-s-leaf-diseases — CC BY 4.0 declared, 2,849 source images; version 1 generates 8,715 images (three outputs per training example). Four source categories include Healthy, *Aculus olearius*, knot disease and peacock spot. Dataset description, original provenance and label-validation method are absent.
- Baraah olive dataset: https://universe.roboflow.com/baraah/olive-bpehy — CC BY 4.0 declared; 3,647 images, no augmentation reported in the inspected version, but source provenance/label evidence not documented.
- new-olive-data: https://universe.roboflow.com/workspace-nukcs/new-olive-data-mez6i — CC BY 4.0 declared; large augmented version and object-detection classes, but no source context or label validation description.
- Yarmouk University olive-plant: https://universe.roboflow.com/yarmouk-university-pcyng/olive-plant — Public Domain declared, only 56 images and three labels; case-level provenance and expert/lab evidence not documented.
- **Decision:** reference-only candidates until raw provenance, class semantics, augmentation lineage, label evidence and split/group leakage are audited. A declared license does not by itself make the labels Gold.

## C. Olive pilot pack and result

Dossiers 34–35 record the 20-case pilot from the Alshammari/Kaggle/Khaos source:
- 20 cases from three source classes (six per class plus two extra cases), selected after excluding all exact-duplicate-group members.
- Selected sample images are detached leaves on a controlled light background; not field-scene photographs.
- Source class set was known in-session; case-to-label key stayed sealed until the response batch.
- Top-1 reference-label match: 9/20 (45%); macro F1≈0.422. The nominal top-3 figure is not informative because all three source classes were included in each differential.
- The pack is unlocked development/reference material; it does not validate the full olive differential.

## Sources
- Alshammari et al. 2022: https://pmc.ncbi.nlm.nih.gov/articles/PMC9357740/
- Kaggle CC0 dataset: https://www.kaggle.com/datasets/habibulbasher01644/olive-leaf-image-dataset
- Khaos CC0 record: https://khaos.uma.es/isidros-opendata/dataset/enfermedades-hoja-de-olivo
- Original GitHub: https://github.com/sinanuguz/CNN_olive_dataset
- 2026 Springer article: https://link.springer.com/article/10.1007/s44163-026-01441-7
- 2025 Al-Jouf article: https://www.sciencedirect.com/science/article/pii/S1110016825010221
- 2026 MDPI Agronomy article: https://www.mdpi.com/2073-4395/16/11/1057
- 2026 Frontiers Horticulture walnut field dataset article: https://www.frontiersin.org/journals/horticulture/articles/10.3389/fhort.2026.1833509/full

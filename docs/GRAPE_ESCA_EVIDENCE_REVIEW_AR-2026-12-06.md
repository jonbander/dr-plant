# Dr.Plant — French and Mediterranean grapevine Esca evidence review

**Review date:** 2026-12-06  
**Scope:** Esca / grapevine trunk disease, cultivar and climate context, field RGB imagery, multispectral imagery, and implications for Dr.Plant.  
**Status:** Research integration only. No new model training, weight modification, or production activation.

## Executive decision

The strongest leaf-level RGB candidate found is the 2026 Portuguese field dataset by Portela et al.: 5,267 captures across five near-balanced classes (healthy, Esca, downy mildew, powdery mildew, erineum mite). It is a **high-priority Phase 0 candidate**, but the archive could not be downloaded because Zenodo returned HTTP 403 to the connected Box network, and the paper documents serious site/date/class confounding. The strongest expertized multi-organ/vine-level candidate remains Tardif et al. (2023): 1,483 RGB vine images from five cultivars and 14 vineyard blocks, with expert field diagnosis and leaf/shoot/bunch annotations. These datasets are complementary, not interchangeable.

The 2026 Plant Disease paper with 493 vineyards is epidemiological evidence, not an image collection. The publisher explicitly reserves AI-training rights. Its findings may guide a human-readable, separately calibrated epidemiological context layer, but neither its text nor supplementary data may be used for model training without permission.

The Italian multispectral dataset (172 captures, six bands) is useful as a separate research modality, not as a direct replacement for phone RGB imagery.

**No training is authorized by this review.** The existing Phase 0 fail-closed gate remains in force.

## 1. Highest-priority leaf-level RGB candidate — Portela et al. (2026), Portugal

- Article: https://doi.org/10.1016/j.dib.2026.112743
- Zenodo concept DOI: https://doi.org/10.5281/zenodo.17343473
- Version DOI: https://doi.org/10.5281/zenodo.17343474
- License: CC BY 4.0 confirmed in Zenodo DataCite metadata.
- Dataset: 5,267 unique leaf captures; each is supplied at 3000×3000 and reduced 1024×1024 resolution. Total archive file count and size remain unverified because the Zenodo API/record returned HTTP 403 from the connected Box network.
- Classes: Healthy 1,122; Downy mildew 1,006; Esca complex 1,000; Powdery mildew 1,126; Erineum mite 1,013.
- Collection: four sites in northern Portugal, in Vinho Verde and Douro regions, during 2024–2025.
- Camera: Redmi Note 12 Pro, 108 MP main camera; automatic camera mode, AI scene optimization and beauty features disabled; natural daylight; leaves photographed at approximately 20–40 cm.
- Metadata: EXIF timestamps, exposure and GPS when available. Healthy filenames include cultivar; symptomatic filenames only timestamps because mixed-variety plots prevented reliable per-leaf cultivar assignment.
- Annotation: initial visual class assignment by one operator, final independent QC by a second reviewer. No laboratory confirmation. No segmentation masks. Some leaves may show multiple symptoms.

### Critical site/time leakage risk

The class counts are close to balanced, but the collection is not balanced across time or sites:
- 2024: Healthy 494 and Downy mildew 499; no Esca, powdery mildew or erineum mite.
- 2025: Healthy 628, Downy mildew 507, Esca 1,000, powdery mildew 1,126 and erineum mite 1,013.
- ESA-IPVC lists only healthy and downy mildew; Abaças lists powdery mildew only; Esca is listed at UTAD, not across all four sites.
- The paper used a random image-level 70/15/15 split. It explicitly states that uneven temporal and spatial distribution prevents temporal or spatial evaluation.
- The reported ConvNeXtV2 accuracy/macro-F1 of 0.9709 and Esca F1 of 0.9933 therefore **must not be treated as independent field generalization performance**. Same-date/site cues can leak into random train/test partitions.

**Dr.Plant use after Phase 0:** this is the preferred candidate for a leaf-level five-class RGB task and a healthy baseline. Before training, retrieve the archive; compare 3000 and 1024 versions; hash all files; extract EXIF timestamps/GPS; reconstruct site/date groups; check class/site/date confounding; and create a site/date-disjoint test. The single-camera acquisition also requires external phone-camera validation. Keep visual Esca labels as “Esca-like leaf symptoms”, not laboratory-confirmed trunk infection.

## 2. Highest-priority multi-organ field image candidate — Tardif et al. (2023)

- Article: https://doi.org/10.1016/j.dib.2023.109230
- Dataset DOI: 10.17632/3dr9r3w3jn.2
- Dataset, current Mendeley version 2: https://data.mendeley.com/datasets/3dr9r3w3jn/2
- License: CC BY 4.0 is stated for the open-access article and dataset record; preserve attribution and re-check current record terms before reuse/redistribution.
- Geography and acquisition: Nouvelle-Aquitaine, France; 2020–2021; 14 vineyard blocks; five cultivars (Cabernet Sauvignon, Cabernet Franc, Merlot, Ugni Blanc, Sauvignon Blanc).
- Total: 1,483 RGB vine images, acquired at approximately 1–2 m using a mounted industrial camera and flash.
- Vine-level labels: field experts assigned the diagnosis/stress category for the photographed vine.
- Symptom-level labels: 744 images have leaf bounding boxes in three classes: Esca symptomatic leaves, Flavescence dorée symptomatic leaves, and confounding leaves.
- Additional labels: 110 images include shoot/bunch annotations; 128 masks cover symptomatic shoots and bunches.
- Critical limitation: this is a deliberately difficult stress/disease collection. Vines were selected because they showed Flavescence dorée, Esca, or confounding symptoms. It is **not** a healthy-vs-diseased dataset and does not supply a broad healthy baseline. Field expert diagnosis is not identical to laboratory pathogen confirmation.

**Proposed use after Phase 0:** task-specific leaf-symptom detection and a differential head (Esca-like / FD-like / confounder / unknown), preserving the distinction between vine-level expert field labels and leaf-level visual annotations. Do not collapse every confounder into healthy.

## 3. Epidemiological and cultivar evidence

### Etienne et al. (2026): 493 vineyards, 10 cultivars, 2003–2022

- DOI: https://doi.org/10.1094/PDIS-01-25-0228-RE
- Journal: Plant Disease; first published 31 March 2026.
- The study models annual Esca foliar-symptom incidence across 493 French vineyards and 10 cultivars over 20 years.
- Reported associations include soil wetness index and evapotranspiration during active growth; mean-temperature effects differ between dormancy and active growth; current-year climate generally has greater influence than the preceding year, conditional on the succession of wet and dry years.
- **Not an image dataset.** No image archive was identified in the publisher record reviewed.
- **Rights restriction:** the publisher states all rights reserved, including text/data mining and AI training. Do not train on the article text or supplementary data without permission.

**Dr.Plant use:** retain a bibliographic reference and use the findings only to motivate an optional epidemiological context layer. Do not treat weather as proof of Esca, do not create image labels from weather, and do not port French coefficients or thresholds to the Syrian coast without local calibration.

### Etienne et al. (2024): 2,082 plots, 36 cultivars, 20 years

- DOI: https://doi.org/10.1111/ppa.13975
- Consolidated French regional surveillance records from 13 wine regions for 2003–2022.
- Reported average annual Esca prevalence was about 74% of plots, with mean incidence around 3.1%; plot age showed a nonlinear association, with 10–30-year-old plots more susceptible depending on cultivar.
- This is regional epidemiology, not a photo dataset. It may overlap in source surveillance with the later 493-vineyard analysis; do not count the two as independent image datasets or independent replications without checking source records.

### Gastou et al. (2024): 46 cultivars in a common garden

- DOI: https://doi.org/10.20870/oeno-one.2024.58.2.8043
- Open access, CC BY 4.0.
- 1,840 vines across 184 subplots and 46 cultivars; field monitoring from 2017–2023.
- Mean annual foliar-symptom incidence varied from 0% to 26% between cultivars. Four cultivars did not express symptoms during the seven-year observation window, while several exceeded 20% mean annual incidence.
- Symptom incidence and severity are different outcomes; severity was not a reliable proxy for incidence.
- A correlation with carbon-isotope discrimination (a proxy for water-use efficiency) was reported; phenological stages and nitrogen status were not significant predictors in this experiment.

**Dr.Plant use:** optional cultivar and vine-age context, never hard-coded resistance/immune labels. A cultivar with zero symptoms in this particular study is not proven immune. If cultivar is unknown, omit the feature rather than guessing.

## 4. Secondary sensing and physiological studies

### Saccuti et al. (2025): Italian multispectral dataset

- Article: https://doi.org/10.1016/j.dib.2025.111712
- Dataset: https://zenodo.org/records/14936376
- DOI: https://doi.org/10.5281/zenodo.14936376
- Zenodo license: CC BY 4.0.
- 172 multispectral image captures, six spectral bands, three Lambrusco cultivars (Ancellotta, Marani, Salamino), from two vineyards in Correggio, Italy; archive approximately 4.8 GB.
- Includes raw/processed imagery, calibration images, health-condition annotations and Python examples.

**Dr.Plant use:** keep as a separate, secondary modality candidate. Do not mix six-band tensors with the RGB phone model unless band alignment, radiometric calibration, preprocessing and a separate inference path are validated. Its capture count is small relative to a broad field RGB dataset.

### Ouadi et al. (2021): sap-flow changes before foliar expression

- DOI: https://doi.org/10.3389/fpls.2021.695846
- In two growing seasons in Bordeaux, sap flow/transpiration in Esca-symptomatic vines was reported to be approximately 40–50% lower than controls around two weeks before visible foliar symptoms.
- This is physiological sensor evidence, not an image-only signal. It supports the idea that visible leaf symptoms may lag internal vine dysfunction; it does not mean a phone image can infer sap flow.

### Ouadi et al. (2019): hydraulic effects and fluctuating symptoms

- DOI: https://doi.org/10.1371/journal.pone.0222586
- Small, controlled Bordeaux study (eight selected vines) found lower sap-flow density in Esca-affected vines and documented changing foliar expression across years.
- Use as mechanistic context only; the small sample is not a basis for a general diagnostic threshold.

### دراسات متوسطية إضافية (إسبانيا، سويسرا، البرتغال)

#### إسبانيا — 47 صنفاً و6,533 كرمة على ثلاثة مواسم (2021)
- DOI: https://doi.org/10.3390/plants10061171
- رصدت الدراسة الإصابات الطبيعية بأمراض خشب العنب في 47 صنفاً خلال 2016–2018. ظهرت أعراض GTD في 18 صنفاً، مع اختلافات بين الصنف والموسم.
- لا تعني الأصناف التي لم تظهر عليها أعراض خلال نافذة الرصد أنها محصّنة؛ كما أن الدراسة تتناول أمراض خشب العنب الأوسع وليس Esca وحده.
- **الاستخدام:** prior ضعيف للصنف والموسم فقط، وليس label أو قائمة مناعة.

#### سويسرا — 19 قطعة Gamaret لأربع سنوات (2025)
- DOI: https://doi.org/10.20870/oeno-one.2025.59.1.7659
- تابعت الدراسة نحو 5,700 كرمة ضمن 19 قطعة لأربع سنوات، ودرست تفاعل خصائص التربة والطقس مع Esca وBotryosphaeria dieback.
- ارتبطت قدرة التربة على الاحتفاظ بالماء بمؤشرات موت الكروم في جزء من المواقع، لكن العلاقة لم تفسر كل القطع. تسلسل الفترات الباردة/الرطبة والحارة/الجافة اختلف بين السنوات.
- **الاستخدام:** يدعم وجود طبقة سياق مناخ/تربة اختيارية، لكنه يمنع وضع قاعدة طقس واحدة أو عتبة مناخية عامة لكل الأصناف والمناطق.

#### فرنسا/أوروبا — 496 كرمة في 21 مزرعة (2025)
- DOI: https://doi.org/10.1128/aem.00782-25
- تحليل مجتمع فطري واسع النطاق عبر 21 مزرعة و496 كرمة خلال عامين لم يجد مجتمعاً فطرياً واحداً يفسر أعراض التدهور في جميع المواقع.
- **الاستخدام:** لا نبني تشخيص Esca على اكتشاف فطر واحد، ولا نساوي بين وجود فطر في الخشب وبين ظهور أعراض ورقية.

#### البرتغال — مايكوبيوم الخشب في كروم متأثرة بـEsca (2019)
- DOI: https://doi.org/10.3389/fpls.2019.00910
- دراسة صغيرة على 10 كروم Cabernet Sauvignon، خمس ذات أعراض ورقية وخمس بلا أعراض، ورصدت 289 مجموعة/نوعاً فطرياً.
- لم يظهر ارتباط بسيط مباشر بين تركيب المجتمع الفطري في الخشب ووجود الأعراض الورقية.
- **الاستخدام:** يؤكد ضرورة فصل الأعراض المرئية عن حالة الخشب والمسبب المرضي؛ صورة الورقة لا تثبت هوية الفطر.

#### إسبانيا — استجابات فسيولوجية وجزيئية في Tempranillo (2022)
- DOI: https://doi.org/10.3390/antiox11091720
- رصدت الدراسة تغيرات فسيولوجية وكيميائية حيوية مرتبطة بـEsca.
- **الاستخدام:** مرجع مستقبلي للقياسات المخبرية أو الحساسات؛ لا تتحول هذه القياسات إلى labels من صور RGB ما لم توجد طريقة قياس مستقلة ومتحقق منها.

**الاستنتاج المشترك:** اختلاف الصنف والبيئة والسنة والمجتمع الفطري يعني أن Dr.Plant يجب أن يخرج أولاً «نمط أعراض ورقية شبيه بـEsca» مع مستوى ثقة وتفريق عن الأمراض/الإجهادات المشابهة، لا أن يزعم تأكيد إصابة الخشب أو تحديد المسبب من صورة واحدة.

## 5. Existing dataset that remains blocked

### Alessandrini et al. (2021): Mendeley Esca/Healthy dataset

- Article: https://doi.org/10.1016/j.dib.2021.106809
- Dataset: https://data.mendeley.com/datasets/89cnxc58kj/1
- Dr.Plant's prior audit recorded 1,770 images and a perfect camera/class confound: Healthy images came from cam3 while Esca images came from cam1/cam2.
- **Decision unchanged:** blocked for current training. Do not reopen based only on the new literature; it needs a defensible camera-balanced design and independent plant/site evaluation.

## 6. Model design changes recommended

1. **Separate image evidence from epidemiological context.** The image branch estimates visible symptoms; a separate context layer may use cultivar, vine age, phenological stage and weather when available. Missing context must remain unknown, not be imputed as a diagnosis.
2. **Use multi-organ evidence where available.** Expert diagnosis uses vine-level context and leaves alone can be confounded. Retain leaf, shoot, bunch and whole-vine annotations as separate targets.
3. **Use explicit differential classes.** For the French field candidate, retain Esca-like leaves, FD-like leaves, confounding leaves and unknown/out-of-scope. Do not turn all confounders into healthy.
4. **Represent temporal fluctuation.** A vine may express foliar Esca symptoms in one year and not another. A single symptom-free photograph must not be labelled healthy solely because no symptoms are visible.
5. **Condition on cultivar only when known.** Use cultivar as a weak prior, never as a deterministic susceptibility or immunity label.
6. **Keep RGB and multispectral modalities separate.** The Italian six-band dataset requires its own calibration and evaluation pipeline.
7. **Preserve abstention.** A low-quality image, unfamiliar cultivar, unrepresented stress or conflicting multi-organ pattern should produce uncertain/needs expert review, not a forced Esca label.

## 7. Phase 0 work required before any training

- [ ] Download the French Mendeley v2 archive to controlled research storage; do not place the large binary archive in Git.
- [ ] Save the source page, license text, version, retrieval date, archive size and SHA-256 in the GitHub evidence register.
- [ ] Inventory all image and annotation files; reconcile the published 1,483 / 744 / 110 / 128 counts.
- [ ] Parse annotation JSON and build an image-level manifest with original source path, vine/plot/block, year, cultivar, annotation type and labels.
- [ ] Determine whether repeated views of a vine exist; group them by vine and block before splitting.
- [ ] Audit exact SHA-256 duplicates, pHash near-duplicates, image crops and overlap against existing Dr.Plant grape datasets.
- [ ] Test class/source/camera/variety/year imbalance; do not allow source signatures to become shortcuts.
- [ ] Review a stratified sample of vine-level and symptom-level labels with an independent viticulture expert.
- [ ] Define a block/site-disjoint validation split and preserve a separate external evaluation set.
- [ ] Only after the above, submit a signed Phase 0 profile and manifest to the existing fail-closed training gate.

## 8. Explicit status after this review

- Literature search and synthesis: completed for the sources listed here; this is a targeted review, not a claim that all Esca literature has been exhausted.
- Portuguese 5,267-image dataset: CC BY 4.0 verified from Zenodo DataCite; **not downloaded or audited because Zenodo returned 403 from Box network**. French Tardif 1,483-image dataset: downloaded, hashed and partially audited; **not approved for training**.
- Italian 172-capture multispectral dataset: identified and Zenodo CC BY 4.0; **not downloaded or band-audited**.
- 493-vineyard Plant Disease study: reference-only; no image dataset identified; publisher AI-training restriction recorded.
- Existing 1,770-image Alessandrini Esca dataset: remains blocked by camera/class confounding.
- Model weights/training: unchanged; no new training performed; production model remains disabled.


# تدقيق المرحلة صفر — مجموعة Tardif الفرنسية للعنب ومرض Esca

**التاريخ:** 6 ديسمبر 2026  
**المصدر:** Mendeley Data v2 — DOI: 10.17632/3dr9r3w3jn.2  
**الترخيص المعلن:** CC BY 4.0  
**المكان المحفوظ:** Box، المسار /workspace/research-data/tardif-esca-v2.zip  
**القرار:** اجتاز فحص الأرشيف والجرد التقني الأولي، لكنه **غير جاهز للتدريب**.

## 1. سلامة الأرشيف والجرد

- حجم الأرشيف: 2,973,234,764 بايت (نحو 2.77 GiB).
- SHA-256: `e0e7656e2eeaa8e6f9223aa7933ecd737b281a95c88ea8812c9bc378e0a96f37`
- اختبار ZIP: ناجح، لا توجد أخطاء في الأرشيف.
- الملفات: 2,355 ملفاً: 1,483 JPG + 744 JSON + 128 PNG.
- كل صور JPG وعددها 1,483 بقياس 2448×2048 وبصيغة RGB.
- كل أقنعة PNG وعددها 128 بقياس 2448×2048.
- جميع ملفات JSON وعددها 744 قُرئت دون أخطاء، وكل ملف منها له صورة JPG شقيقة موجودة داخل مجلده.
- 226 ملف JSON يحمل قيمة imagePath قديمة أو مختلفة عن اسم الصورة الشقيقة. أمكن ربط كل ملف بالصورة الشقيقة وفق بنية الأرشيف، لكن يجب الاحتفاظ بهذه الملاحظة وعدم تجاهلها.
- جميع صور JSON المضمنة (744) لها الأبعاد المسجلة نفسها. بصمة pHash للصورة المضمنة تطابقت مع الصورة الأصلية في 699 حالة، وكانت المسافة 2 في 45 حالة؛ وهذا يتفق مع إعادة ترميز/ضغط الصورة، لا تطابق بايتات.

## 2. توزيع الصور والوسوم

يتوزع إجمالي 1,483 صورة إلى:
- 611 صورة في مجلدات التصنيف على مستوى الكرمة: CONF=199، CONF+=77، ESCA=107، FD=228.
- 744 صورة في مجلدات تحديد الأعراض مع ملفات JSON.
- 128 صورة مرتبطة بأقنعة التقسيم.

تعداد أشكال الوسوم داخل ملفات JSON:
- confounding leaf: 20,065
- FD leaf: 9,022
- ESCA leaf: 2,445
- facteur confondant +: 1,115
- symptomatic shoot: 920
- symptomatic bunch: 201
- autre: 36
- *: 3

الوسوم الإضافية `facteur confondant +` و`autre` و`*` غير موضحة بما يكفي في وصف البيانات المنشور. لا يجوز دمجها تلقائياً مع confounding leaf أو تحويلها إلى healthy. يجب الحصول على تفسير موثق أو مراجعة اختصاصي.

**لا توجد فئة سليمة واسعة (healthy vines) في تصميم هذه المجموعة.** الصور جُمعت من كروم ظهرت عليها Esca أو Flavescence dorée أو أعراض/إجهادات مربكة؛ لذلك لا يمكن استعمالها وحدها لبناء مصنف سليم مقابل مريض.

## 3. التكرارات والتشابه

فحص SHA-256 لجميع الصور:
- 36 مجموعة تكرار مطابق تماماً، مع 36 نسخة إضافية.
- 18 مجموعة هي إعادة استخدام مقصودة للصورة نفسها بين مجموعة أقنعة التقسيم ومجموعة تحديد الأعراض.
- 15 مجموعة تعيد استخدام الصورة نفسها بين تصنيف الكرمة وتحديد الأعراض.
- مجموعتان فيهما تكرار داخل مجلدات تحديد الأعراض.
- مجموعة واحدة فيها تعارض خطير: الصورة نفسها موجودة تحت فئتي الكرمة M21/CONF+ وM21/FD.

بفحص 64-bit DCT pHash (صور رمادية 32×32، عتبة Hamming ≤6)، ظهرت 7 أزواج إضافية قريبة بصرياً، وتحتاج مراجعة بشرية قبل تقسيم البيانات.

**النتيجة:** لا يجوز اعتبار كل ملف JPG عينة مستقلة. يجب ربط النسخ المتطابقة والمتقاربة في مجموعة واحدة ومنع تسربها بين التدريب والتحقق والاختبار.

## 4. أقنعة التقسيم

الأقنعة الـ128 بقياس الصورة الأصلية. ظهرت أربعة ألوان RGB رئيسية (أسود/أزرق/أخضر/أحمر)، لكن الجرد وجد 367 لوناً فريداً و12,622 بكسلاً بلون غير مطابق للألوان الأربعة الرئيسية، معظمها درجات زرقاء وسيطة. قد تكون حوافاً مضادة للتعرج، لكن يلزم التحقق من خريطة الألوان قبل تحويلها إلى أقنعة فئوية. لا نفترض الآن أي لون يمثل أي فئة.

## 5. نواقص تمنع التدريب

1. لا يوجد في الأرشيف ربط موثوق لكل صورة برقم الكرمة أو الصف/القطعة/البلوك/المزرعة/جلسة التصوير. المقال يذكر 14 بلوكاً، لكن الأرشيف لا يربط الملفات بهذه البلوكات.
2. لذلك لا يمكن حالياً إنشاء تقسيم مستقل حسب الموقع/البلوك، ولا يجوز تخمين المجموعات من تسلسل أسماء الملفات.
3. يوجد تعارض واحد مؤكد في تصنيف الكرمة بين FD وCONF+، إضافة إلى تسميتين/ثلاث تسميات غير موثقة.
4. سبعة أزواج pHash قريبة تحتاج مراجعة، و36 مجموعة SHA يجب ربطها كنسخ لنفس الأصل.
5. لم تتم بعد مراجعة عينة طبقية بواسطة اختصاصي مستقل، ولم يتم فحص التداخل مع بقية مجموعات Dr.Plant.

## 6. القرار التنفيذي

- الأرشيف محفوظ على Box، وسلامته وجرده وبصماته SHA-256 موثقة.
- المجموعة أصبحت **مرشحاً موثقاً لمرحلة Phase 0** وليست مجموعة تدريب معتمدة.
- يمنع التدريب أو إدخال أوزان جديدة قبل حل تعارض FD/CONF+، وتفسير التسميات الإضافية، والحصول على بيانات site/block/vine/session أو اتفاق تقسيم بديل يراجعه خبير، وإكمال فحص التكرار والتداخل ومراجعة الخبراء.
- لا تغيير على أوزان Dr.Plant أو manifests الإنتاج أو حالة تفعيل النموذج.

## 7. ملفات التدقيق المرفقة

- `tardif-esca-v2-audit-report.json`: ملخص نتائج التدقيق.
- `tardif-esca-v2-all-files-sha256.csv`: بصمات SHA-256 لكل ملفات الأرشيف.
- `tardif-esca-v2-image-manifest.csv`: بيانات الصور وpHash.
- `tardif-esca-v2-annotation-manifest.csv`: ربط ملفات JSON بالصور وتعداد الوسوم.
- `tardif-esca-v2-exact-duplicate-groups.csv`: مجموعات التكرار المطابق.
- `tardif-esca-v2-phash-near-duplicates-h6.csv`: أزواج pHash القريبة.


## 9. Dataset priority decision

1. **Portuguese Portela et al. (2026):** highest priority for leaf-level RGB classification because it has 5,267 field captures, a healthy class and four differential conditions. Not downloaded yet; class/date/site confounding is a mandatory audit target.
2. **French Tardif et al. (2023):** highest priority for expertized vine-level/multi-organ differential detection (Esca, FD and confounders), with masks and boxes. Downloaded and partially audited; training blocked until the recorded Phase 0 blockers are resolved.
3. **Italian Saccuti et al. (2025):** secondary six-band multispectral research branch only.
4. **French 493-vineyard, Spanish 47-cultivar, Swiss 19-plot and other epidemiology papers:** context and weak priors only, not image labels.

No model weights were changed in this review. The knowledge base and research evidence were updated; all model training remains gated.

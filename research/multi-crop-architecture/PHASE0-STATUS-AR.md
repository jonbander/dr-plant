# Dr.Plant — تقرير حالة Phase 0 ومصدر الحقيقة البحثي
تاريخ الفحص: 2026-12-07
الفرع: `research/multi-crop-architecture-v1-2026-12-07`

## الحالة الحاسمة
**Phase 0: NO-GO. التدريب والتفعيل الإنتاجي غير مصرح بهما.**
هذا التقرير يوحد حالة الأدلة والقرارات، ولا يدعي أن المراجعة البشرية أو التدريب قد أُنجزا.

## ما تحقق في GitHub
- بنية متعددة المحاصيل موثقة في `ARCHITECTURE-AR.md`: العنب أول بوابة بحثية؛ الحمضيات والزيتون والجوز خبراء منفصلون لاحقاً، ولا يرث محصول اعتماد الآخر.
- الصفوف الفرنسية الـ284 من مفتاح Dryad محفوظة في `dryad-french-vine-key.csv`. أُعيد التحقق من الملف الكامل المستلم في 2026-12-09؛ يضم 2,550 مفتاح موقع كرمة فريداً، منها 284 موقعاً فرنسياً، تقابل 145 قيمة `dvit` أساسية فقط. هذا يتيح اختيار 150 موقعاً مختلفاً نظرياً، وليس 150 قيمة dvit مستقلة. انظر `DRYAD-KEY-AUDIT-2026-12-09-AR.md`.
- سكربت إعداد عينة Gold Mask وواجهة مراجعة قابلة لتوليد دفعات جديدة ومدقق group split موجودة ومختبرة.
- خريطة labels المرشحة للعنب بحثية فقط؛ لا تُنشئ IDs إنتاجية.
- سجل المحاصيل يحدد 0 أقنعة Gold مقبولة حتى الآن.
- اختبارات البحث: 25 اختبار Python ناجح في الفحص السابق؛ اختبارات التطبيق 60/60، lint وbuild ناجحة في الفحص السابق. هذه الاختبارات تتحقق من الأدوات، لا من صحة labels أو المراجعة البيولوجية.


## GVLiD V5 — تدقيق الأرشيف الأصلي (2026-12-09)
- نُزّل أرشيف Mendeley V5 الأصلي وفُك ضغطه؛ 3,477 صورة و3,477 سجل metadata، وجميع الصور تطابق نسخة Hugging Face بايتاً ببايت.
- كشف التدقيق 1,344 اختلافاً بين أسماء مجلدات الفئات و`metadata.json`، معظمها تبديل 671 صورة بين Healthy وLeaf Blight. عينة المؤلفين ذات 200 صورة: 198 تسمية متفقاً عليها في الجولة الثانية تطابق metadata جميعها، و66 منها تختلف عن اسم المجلد. لذلك metadata هي التسمية المرشحة مؤقتاً، لا أسماء المجلدات.
- 446 مجموعة تكرار مطابق، 1,068 نسخة زائدة، 437 مجموعة تمتد عبر معرفات مزارع مختلفة، و183 زوج pHash مرشحاً (182 عبر تسميات metadata مختلفة).
- الأرشيف يذكر 28 مزرعة فقط، وجميع الصور بتاريخ 2023-06-15 ومن جهاز واحد، خلافاً لبيانات الورقة (34 مزرعة، يوليو–نوفمبر، جهازان).
- لا يبقى Black Rot ضمن 1,779 مرشحاً منفرداً بعد عزل exact/pHash؛ 100 بصمة Black Rot الفريدة كلها ضمن مجموعات تكرار.
- القرار: GVLiD V5 لا يزال NO-GO للتدريب ولتقييم vineyard-disjoint حتى يرد المؤلفون على تناقضات التسميات والمزارع والتصوير، وتُراجع أزواج التشابه. التفاصيل والسكربت في `research/2026-12/gvlid-v5/GVLID-V5-ORIGINAL-ARCHIVE-AUDIT-2026-12-09-AR.md`.


## Portela North Portugal V1 — مصدر حقلي جديد (2026-12-09)
- استعدنا السجل النشط `Zenodo 17343474` بعد أن كان DOI المفاهيمي 17343473 غير متاح. نزّلنا نسخة 1024×1024 (770,067,930 bytes) وتطابق MD5 مع الناشر؛ ZIP سليم.
- 5,267 صورة، 5,257 SHA-256 فريدة، 10 مجموعات تكرار مطابق، مجموعة واحدة بتسميتين مختلفتين، و11 زوج pHash للمراجعة.
- لا توجد تكرارات exact أو pHash مع GVLiD V5 أو FieldVitis V2 أو ESCA Mendeley V1 أو PlantDoc في الفحص الحالي.
- الصور موزعة على 17 تاريخاً؛ الورقة تذكر أربعة كروم لكن الأرشيف لا يربط كل صورة بمعرف الكرم/الموقع، ولا توجد EXIF أو ملف مراجعين. تسميات المرض مبنية على الأعراض المرئية دون تأكيد مخبري.
- القرار: مصدر حقلي عالي الأولوية، لكن التدريب وادعاء vineyard-disjoint ممنوعان حتى نحصل على site/vine IDs ونراجع الزوج المتعارض وpHash والlabels. انظر `research/2026-12/PORTELA-GRAPEVINE-FIELD-DATASET-AUDIT-2026-12-09-AR.md`.


## اختبار عبور للنماذج الحالية على Portela (2026-12-09)
- شُغّل Grape Fusion V1 وGVLiD Esca V1 كما هما على 5,267 صورة Portela باستخدام ONNX Runtime CPU؛ لم يتم التدريب أو تغيير الأوزان.
- Grape Fusion تنبأ Brown Spot في 3,879/5,267 صورة رغم أن الفئة غير موجودة في Portela؛ تطابقه الاستكشافي مع Downy=2.19% وHealthy=0.45%.
- GVLiD Esca الثنائي تنبأ Esca في 60.8% من Downy، و57.0% من Erineum Mite، و67.4% من Powdery Mildew، بمتوسط ثقة مرتفع؛ كما طابق Healthy في 55.7% فقط.
- هذه ليست دقة رسمية لأن تسميات Portela symptom-based ولا توجد IDs مزرعة لكل صورة؛ لكنها تكشف فشل تعميم وثقة زائدة خارج النطاق. القرار: لا تفعيل، ولا معايرة من هذه البيانات وحدها؛ نحتاج OOD/abstention واختباراً متعدد الأمراض بعد Phase 0.
- التقرير والسكربت والملخص في `research/2026-12/PORTELA-EXTERNAL-ONNX-SANITY-CHECK-2026-12-09-AR.md` و`research/2026-12/portela-onnx-eval/`.

## أرشيف Dryad Vitis vinifera — تم الاسترجاع والتحقق (2026-12-09)
المصدر الأصلي Dryad DOI `10.5061/dryad.g79cnp5mn`؛ نسخة Zenodo المطابقة `5001792` بترخيص CC0-1.0.
- تم تنزيل `Vitis_vinifera_images.tgz` كاملاً: 2,323,266,660 بايت؛ MD5 وSHA-256 المحليان يطابقان بصمات الناشر. `key.csv` داخل الأرشيف يطابق SHA-256 لملف المستخدم تماماً.
- استخرجنا 4,950 صورة سليمة من خمسة مجلدات؛ لا يوجد تكرار SHA-256 مطابق. رُبطت 4,907 صور بالمفتاح، وبقيت 43 صورة بلا مفتاح مطابق، فعُزلت من accession split.
- توجد 2,429 مجموعة vine مطابقة و1,245 قيمة dvit أساسية في الصور المطابقة. الجزء الفرنسي: 504 صور، 272 موقع vine، 145 dvit، 125 cultivar خام.
- pHash عند Hamming≤6 غير مناسب كحاجز dedupe هنا؛ يفرط في رصد تشابه شكل الأوراق. SHA exact لا يظهر تكرارات. 26 زوجاً عند Hamming≤2 بقيت قائمة تشابه مورفولوجي للمراجعة، لا تكراراً مؤكداً.
- أنشأنا 150 قناع silhouette تلقائياً لصور فرنسية من 150 موقع vine و145 dvit و125 cultivar. متوسط استقرار Otsu=0.9966، ومتوسط اتفاق طريقة خلفية لونية مستقلة=0.9972، وأدنى IoU=0.966. هذه **preannotations فقط**؛ reviewer 1 وreviewer 2 والتحكيم جميعها Pending؛ جهزنا صفحة مراجعة محلية للهاتف لتسجيل القرارات وتصدير CSV، وعدد Gold masks المقبولة ما زال **0**.
- حُفظت حزمة الأقنعة على Box: `/workspace/research-data/dryad-vitis-zenodo/dryad-french-150-leafmask-candidates-2026-12-09.zip` (50 MB)، مع masks وoverlays وcontact sheets وmanifest.
- أعددنا split morphology مرشحاً 3-fold على 284 صورة/20 صنف/71 dvit، grouped by dvit، كل الأصناف موجودة في folds الثلاثة، ولا يوجد dvit leakage. fold sizes 93/96/95. لم يتم التدريب.
- الاستخدام: morphology/cultivar فقط؛ الصور controlled lightbox وليست صور أمراض حقلية ولا تحتوي disease labels. التقرير الكامل `research/2026-12/DRYAD-VITIS-VINIFERA-ARCHIVE-AUDIT-2026-12-09-AR.md`.

## أرشيف Tardif Esca V2 الموجود في Box — تدقيق جزئي سابق، وليس اعتماداً
المصدر: Mendeley DOI `10.17632/3dr9r3w3jn.2`، الورقة DOI `10.1016/j.dib.2023.109230`، الترخيص المبلغ عنه CC BY 4.0.
- أرشيف Box: `/workspace/research-data/tardif-esca-v2.zip`, 2,973,234,764 bytes؛ SHA-256 `e0e7656e2eeaa8e6f9223aa7933ecd737b281a95c88ea8812c9bc378e0a96f37`; ZIP integrity passed.
- تقرير التدقيق السابق يذكر 1,483 JPEG، و744 JSON annotation، و128 PNG mask، و367 لون RGB فريد في masks؛ وجود ألوان كثيرة غير معيارية يتطلب مراجعة palette؛ هذه الأقنعة symptom-scale وليست leaf-silhouette Gold masks، ولا تُحسب ضمن دفعة Dryad المورفولوجية.
- تم الإبلاغ عن 36 مجموعة exact duplicates، و67 زوج pHash مرشح غير مطابق SHA، وتعارض label للصورة ذات SHA نفسها بين M21/CONF+ وM21/FD.
- حقول site/block/vine/session غير موجودة في هذا الأرشيف بحسب التدقيق؛ لا يوجد healthy-vine baseline في تصميم البيانات؛ mapping labels وexpert sample review غير مكتملان.
- هذه الملفات وتقرير التدقيق موجودة على Box ضمن `/workspace/research-data/tardif-esca-v2-audit/` ولم تُنسخ بعد إلى هذا الفرع كمرفقات evidence؛ النتائج هنا ملخص من التقرير السابق لا إعادة تدقيق في هذه اللحظة.
- لا يمكن استخدام هذه البيانات لتدريب جديد أو split biologically group-disjoint قبل معالجة التضارب والـ provenance.

## شروط الإغلاق التي لا يمكن إتمامها آلياً أو بلا مصدر البيانات
1. مراجعة 150 قناع Dryad بشرياً بواسطة مراجعين مستقلين، وحسم الاختلافات وتوثيق خبير؛ استخراج الصور والتحقق تم بالفعل.
2. مراجعة حدود الأقنعة المرشحة يدوياً من قبل مراجعين مستقلين؛ الأقنعة الحالية preannotations آلية فقط.
3. مراجعة الاتفاق والخلافات، ثم حسم خبير موثق؛ حتى الآن المقبول Gold masks = 0.
4. معالجة ترخيص/نسب كل مصدر، semantic label mapping، IDs المناسبة، وإزالة duplicate/leakage المرشحة مع مراجعة.
5. إعداد split مستقل حسب vine/site/session الموثق واجتياز المدقق.
6. بعد إغلاق Phase 0 فقط: ablation color-only / shape-only / fusion على splits مقفلة، مع قياس موثق. لا تدريب قبل ذلك.

## حماية الإنتاج
`public/models/plant-disease/manifest.json` بقي `enabled:false` و`reviewStatus:candidate`، و`labels.json` فارغ. لا merge إلى main، لا تغيير أوزان، ولا تفعيل إنتاجي ضمن هذه المهمة.

## الروابط المرجعية داخل الفرع
- `ARCHITECTURE-AR.md`
- `DECISION-LOG-AR.md`
- `README-GOLD-MASK-EXPANSION-AR.md`
- `GOLDMASK-DATA-CARD-AR.md`
- `crop-expert-registry.json`
- `grape-source-label-map-candidate.json`
- `DrPlant_GoldMask_150_Images_Colab.ipynb`
- `scripts/research/prepare_dryad_goldmask_batch.py`
- `scripts/research/build_gold_mask_review_page.py`
- `scripts/research/verify-splits.py`

**الخلاصة:** تم استرجاع أرشيف Dryad وفحصه وتجهيز 150 preannotation masks وصفحة مراجعة محلية، كما اختُبرت النماذج الحالية على مصدر حقلي خارجي وكُشف فشل تعميمها. بوابة Phase 0 لم تُغلق بعد؛ الحاجز الأساسي الآن هو مراجعتان بشريتان مستقلتان للأقنعة والتحكيم الخبير، مع استكمال metadata والتقسيم المستقل. Gold masks المقبولة = 0، ولا تدريب جديد أو تفعيل إنتاجي.

## أبحاث إضافية تمت مراجعتها بعد نقطة التحقق (2026-12-09)
- Burmese Grape Leaf Disease Dataset: 3,103 أصلية من موقعين، CC BY 4.0، لكن الأرشيف الأصلي 7.9 GB ولا يثبت الوصف العام وجود per-image vine/session IDs. مرشح مشروط بتدقيق metadata والتكرار، وليس جاهزاً للتدريب.
- Italian multispectral vineyard dataset: Zenodo 14936376، 4.8 GB، CC BY 4.0، 172 captures بستة أطياف، وSESSION يربط الصور بالنبتة؛ توجد جلستان موسومتان FD+Esca معاً، لذلك يجب الحفاظ على multi-label semantics وعدم فصل capture/band عن plant group. مرشح بحثي عالي القيمة بعد Phase 0، لا يدمج مع RGB.
- Moroccan grape-bunch powdery mildew dataset: 2,068 صور عناقيد من كرم واحد/موسم واحد، درجات شدة مرئية أربعية؛ وحدة عضو نباتي منفصلة وليست صور أوراق.
- French hyperspectral reference: 205 ورقة/7 أصناف، visible-NIR تحت ظروف مضبوطة، وفيه أعراض حيوية وغير حيوية؛ مرجع طيفي صغير وليس اختباراً حقلياً.
- دراسة 2026 عن معايرة الثقة والتحقق الخارجي: مجموعة اختبار تركية 500 صورة/أربعة كروم لم تؤكد الدراسة إتاحتها للعامة؛ البيانات متاحة بطلب المؤلف. أظهرت أن الثقة الخام قد تكون مفرطة وأن temperature scaling يحسن calibration لكنه لا يصلح أخطاء التصنيف نفسها.

التفاصيل ومصادر DOI والقرارات في:
research/2026-12/GRAPE-BURMESE-DATASET-AND-UNCERTAINTY-RESEARCH-2026-12-09-AR.md

**هذه الاكتشافات توسّع خطة الأدلة فقط؛ لا تغيّر قرار NO-GO ولا تسمح بتدريب أو تفعيل.**


## إعادة ترتيب أولوية خبراء العنب
- **Tardif V2 الفرنسي** هو المصدر الأهم للـmulti-organ differential diagnosis: 1,483 صورة كرمة كاملة، خمس أصناف، موسمان، 14 vineyard blocks حسب الورقة، تشخيص كرمة بخبرة ميدانية وتعليقات أعراض على الأوراق/الأفرع/العناقيد. لكن نسخة الأرشيف المدققة لا توفر mapping موثوقاً لكل صورة إلى block/vine/session؛ 36 مجموعة exact duplicate، 67 زوج pHash، وتعارض تسمية لنفس SHA. لذلك يبقى عالي الأولوية ومحجوباً عن التدريب.
- **Italian multispectral** يقدم plant SESSION واضحاً وستة أطياف، لكنه صغير (172 captures/كرمتان) ويتطلب معايرة طيفية؛ ليس امتداداً مباشراً لنموذج RGB.
- **3D2cut** يقدم بنية الكرمة والعقد/الأفرع في 1,511 صورة فرنسية، لكنه بخلفية زرقاء/بيضاء وترخيص CC BY-NC-SA 4.0؛ يصلح كمرجع مورفولوجي بحثي غير تجاري فقط، وليس مرضياً.
- المعمارية المقترحة أصبحت متعددة المراحل والأعضاء: scope gate → organ/context router → leaf/shoot/bunch specialists → symptom evidence → differential diagnosis → cross-organ reasoning → uncertainty/abstention. كل وحدة لها بوابة بيانات وتقييم مستقلة. التفاصيل في تقرير أبحاث العنب المشار إليه أعلاه.

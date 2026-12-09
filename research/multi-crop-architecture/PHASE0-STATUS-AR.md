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

## أرشيف Dryad — قيد تنزيل

تم استلام ملف `key.csv` الكامل وإعادة تدقيقه في 2026-12-09؛ تطابقت بصمته مع بطاقة البيانات، ولم يغيّر ذلك حالة تنزيل الأرشيف. الملف مفتاح metadata ولا يحتوي الصور. انظر تقرير التدقيق المرفق.
المصدر: DOI `10.5061/dryad.g79cnp5mn`، أرشيف `Vitis_vinifera_images.tgz`، الحجم 2,323,266,660 bytes، SHA-256 المنشور `ee50bc6ca94caee684e9cf88859c646f0a263456b75118f2e501a4cfb0061eb1`.
- واجهة Dryad العامة أعادت بيانات الملف ومفتاح CSV وREADME، لكن endpoint تنزيل الأرشيف أعاد HTTP 401 (يطلب Bearer token).
- لذلك لم يتم استخراج دفعة 150 صورة في هذه المهمة. وجود المفتاح والسكريبت لا يعني أن صور الدفعة موجودة.
- القناع المطلوب لهذه الدفعة هو silhouette الورقة؛ ليس lesion mask ولا label مرض.

## أرشيف Tardif Esca V2 الموجود في Box — تدقيق جزئي سابق، وليس اعتماداً
المصدر: Mendeley DOI `10.17632/3dr9r3w3jn.2`، الورقة DOI `10.1016/j.dib.2023.109230`، الترخيص المبلغ عنه CC BY 4.0.
- أرشيف Box: `/workspace/research-data/tardif-esca-v2.zip`, 2,973,234,764 bytes؛ SHA-256 `e0e7656e2eeaa8e6f9223aa7933ecd737b281a95c88ea8812c9bc378e0a96f37`; ZIP integrity passed.
- تقرير التدقيق السابق يذكر 1,483 JPEG، و744 JSON annotation، و128 PNG mask، و367 لون RGB فريد في masks؛ وجود ألوان كثيرة غير معيارية يتطلب مراجعة palette.
- تم الإبلاغ عن 36 مجموعة exact duplicates، و67 زوج pHash مرشح غير مطابق SHA، وتعارض label للصورة ذات SHA نفسها بين M21/CONF+ وM21/FD.
- حقول site/block/vine/session غير موجودة في هذا الأرشيف بحسب التدقيق؛ لا يوجد healthy-vine baseline في تصميم البيانات؛ mapping labels وexpert sample review غير مكتملان.
- هذه الملفات وتقرير التدقيق موجودة على Box ضمن `/workspace/research-data/tardif-esca-v2-audit/` ولم تُنسخ بعد إلى هذا الفرع كمرفقات evidence؛ النتائج هنا ملخص من التقرير السابق لا إعادة تدقيق في هذه اللحظة.
- لا يمكن استخدام هذه البيانات لتدريب جديد أو split biologically group-disjoint قبل معالجة التضارب والـ provenance.

## شروط الإغلاق التي لا يمكن إتمامها آلياً أو بلا مصدر البيانات
1. استخراج 150 صورة Dryad فعلياً والتحقق من SHA-256 والأبعاد والمجموعات.
2. رسم حدود الأوراق على الصور من قبل مراجعين بشريين مستقلين، دون اعتماد تلقائي.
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

**الخلاصة:** أدوات التحضير والحوكمة أُنجزت، لكن بوابة Phase 0 نفسها لم تُغلق. الحاجز المتبقي الأساسي هو الحصول على الأرشيف واكتمال مراجعة بشرية/خبيرة حقيقية؛ لا يجوز تمثيل ذلك على أنه مكتمل.


# Phase 0 — تدقيق metadata لمجموعتي عنب GVLiD وExpertized
**التاريخ:** 2026-12-03  
**الفرع:** `research/phase0-grape-dataset-metadata-audit-2026-12-03`  
**الحالة:** تدقيق metadata منشور المصادر مكتمل جزئياً؛ الأرشيفات الأصلية لم تُستخرج؛ **قرار التدريب: NO-GO**.

## ملخص القرار
- يمكن الاحتفاظ بالمجموعتين كمرشحين بحثيين محدودي النطاق، وليس كبيانات جاهزة للتدريب/الاختبار النهائي.
- GVLiD مفيدة لدراسة تصنيف أوراق العنب داخل مصدر واحد مع إمكانية تقسيم مجموعات حسب `vineyard`، لكن لا تثبت وحدها التعميم إلى الساحل السوري أو أوروبا أو مصادر تصوير مستقلة.
- Expertized مفيدة لدراسة تشخيص الكرمة على مستوى النبات/العضو والتعامل مع أعراض متشابهة، خصوصاً Esca وFlavescence dorée والـconfounders. ليست مجموعة leaf-only متجانسة.
- لم يتم تحميل الأرشيف أو فك ضغطه: روابط Mendeley public-api للـZIP أعادت HTTP 403 من بيئة Firecrawl. لم نفحص ملفات الصور الفعلية أو SHA/pHash أو manifest لكل صورة.
- لا نبدأ التدريب وفق بوابة Phase 0 القائمة. ولا نغير `main` أو manifest الإنتاج.

## 1. GVLiD — تدقيق metadata على كامل 3,477 سجل HF
**المصدر:** Mendeley Data V5 DOI `10.17632/wkymf8bhcg.5`, CC BY 4.0. نسخة HF منشورة تحت `Project-AgML/gvlid_grapevine_leaf_disease` ومرخصة CC BY 4.0.  
روابط: [Mendeley V5](https://data.mendeley.com/datasets/wkymf8bhcg/5) · [HF Dataset](https://huggingface.co/datasets/Project-AgML/gvlid_grapevine_leaf_disease) · [مقال البيانات 2026](https://pmc.ncbi.nlm.nih.gov/articles/PMC13490563/).

### نتائج تعداد السجلات
جرى استرجاع جميع 3,477 صفاً من HF dataset viewer، وفحص العدادات والتجميعات، لا مجرد عينة:

| المقياس | نتيجة HF rows |
|---|---:|
| عدد الصفوف | 3,477 |
| الأبعاد المعلنة | 1080×1080 |
| حقول schema | image, label, disease_type_metadata, vineyard, latitude, longitude, capture_time, lighting, weather |
| عدد مجموعات vineyard المميزة | 28 |
| تواريخ الالتقاط المميزة | 1 (2023-06-15) |
| إحداثيات GPS المميزة | 28 زوجاً |
| السجلات ذات metadata مفقود من الحقول السبعة المفحوصة | 0 |
| تكرار أزواج الإحداثيات بين السجلات | نعم؛ الإحداثي يعاد لكل صورة في المجموعة |
| تكرار timestamp الدقيق | نعم؛ توجد أوقات مشتركة بين سجلات متعددة |

### العدّ بحسب disease_type_metadata (الصفوف الكاملة)
| الفئة | عدد الصفوف |
|---|---:|
| Healthy | 1,109 |
| Esca | 888 |
| Black Rot | 809 |
| Leaf Blight | 671 |
| **الإجمالي** | **3,477** |

تنبيه: Dataset card على HF/المقال المنشور يعرض أرقاماً قريبة لكن مختلفة بفارق سجل واحد في Black Rot وLeaf Blight (808 و672 بدلاً من 809 و671). هذه إشارة إلى اختلاف/عدم تطابق في مصدر التسمية أو تمثيلها. يلزم فحص archive الأصلي، ملف metadata، واسم مجلد الصورة لكل حالة قبل بناء label map نهائي. لا نخفي هذا الفرق ولا نختار رقم البطاقة على أنه حقيقة مؤكدة.

### خصائص المجموعات ومخاطر الاستقلال
- كل Vineyard يحتوي سجلات من الفئات الأربع، وهذا قد يسمح بتقسيم group-disjoint stratified تقريبياً باستخدام vineyard IDs.
- أسماء Vineyard وGPS تعطي group proxy؛ لكنها لا تثبت معرف نبات/كرمة مفرداً أو جلسة تصوير مستقلة أو lineage لكل صورة.
- كل الصور في تاريخ واحد بحسب metadata الظاهر، لذا لا يوجد اختبار مستقل عبر موسم/تاريخ.
- صفوف metadata فيها lighting/weather قيم من ثلاث فئات، ولكن لا نعدها تلقائياً سجلات قياس بيئي حقيقية؛ المقال وHF card يتضمنان اختلافات في تفاصيل التوثيق. تحتاج مقارنة بملفات المصدر وقراءة metadata الأصلية.
- المقال يذكر وجود device model وchecksum وuncertain flag ومراجعة خبراء؛ هذه الحقول/الملفات لم تتحقق بعد في الأرشيف. لا نعتبر الادعاء المنشور تحققاً برمجياً من نسختنا.
- الصور 1080×1080 عالية الدقة وميدانية من Maharashtra، الهند؛ تبقى domain shift واضحاً عن الساحل السوري.

### تقسيم تجريبي مقترح (بعد استعادة الملفات فقط)
- منع random image split كاختبار استقلال.
- إنشاء splits على مستوى vineyard group؛ يمكن استخدام 18 مجموعة train / 5 validation / 5 test كنقطة بدء، مع stratification تقريبي حسب الفئة وتوثيق أن كل vineyard group حصرية في split واحد. العدد المقترح ليس split معتمد ولا ينبغي تطبيقه دون رؤية الملفات والتحقق من التداخل.
- ثم إجراء SHA-256 exact duplicate، pHash near duplicate، image embedding/cluster review، وإعادة فحص تداخل الصور مع بقية مصادر DrPlant.
- اختبار خارجي منفصل من مصادر حقلية متوسطية/سورية لا بد أن يبقى مستقلاً تماماً عن هذه المجموعات.

## 2. Expertized — تعريف الاستخدام وحدود المهمة
**المصدر:** Malo Tardif، Mendeley Data V2 DOI `10.17632/3dr9r3w3jn.2`, CC BY 4.0.  
روابط: [Mendeley V2](https://data.mendeley.com/datasets/3dr9r3w3jn/2) · [PubMed summary](https://pubmed.ncbi.nlm.nih.gov/37383825/) · [Data in Brief paper PDF](https://oskar-bordeaux.fr/bitstream/handle/20.500.12278/187440/EGFV_DataBrief_2023_Tardif.pdf?isAllowed=y&sequence=1#page=1).

حسب الصفحة الرسمية والورقة:
- 1,483 صورة RGB حقلية للكرمة؛ جمع proximal sensing على بعد يقارب 1–2 متر مع camera/flash صناعي.
- خمسة أصناف عنب: Cabernet Sauvignon, Cabernet Franc, Merlot, Ugni Blanc, Sauvignon Blanc؛ جمع على سنتين 2020 و2021.
- التشخيص الخبير على مستوى الكرمة (vine-scale)، وليس لكل صورة ورقة منفردة بالضرورة.
- 744 صورة عليها تعليقات أوراق ضمن ثلاث فئات: FD symptomatic leaves، Esca symptomatic leaves، Confounding leaves. الفئة الأخيرة تشمل أوراقاً أخرى غير سليمة/غير مصنفة ضمن الفئتين المحددتين، لذا لا يجوز تحويلها إلى Healthy دون إثبات.
- 110 صور عليها تعليقات bunch/shoot؛ 128 segmentation masks منشورة، لكن يلزم تحديد هدف كل قناع (shoot/bunch/leaf/lesion) من ملفات الأرشيف.
- صور المجموعة مناسبة لبحث السياق على مستوى الكرمة، وdetect/segment annotations بحدود المهمة. لا تدمجها مباشرة مع GVLiD على label set واحد، لأن scale/annotation semantics مختلفة.
- المراجعة المنشورة تذكر 14 vineyard blocks في فرنسا؛ هذا ليس إثباتاً بأن archive الحالي يحتوي mapping قابل للاستخدام لكل image إلى block/plant/session. يجب فحص manifest الأصلي.
- الوصول إلى الأرشيف لم ينجح: endpoint العام ZIP أعاد HTTP 403 من بيئة الاستكشاف. لذلك license معلن على المصدر، لكن لم يُنشأ local file-level inventory أو hash.

## 3. إجراءات لم تتم (لا ندعي اكتمالها)
1. تنزيل الأرشيفين وفكهما؛ روابط Mendeley العامة أعادت 403.
2. فحص ملفات README/metadata الأصلية وimage filenames.
3. مطابقة folder label مقابل metadata label وفحص حالات التعارض.
4. SHA-256 exact duplicates وpHash near duplicates، بما في ذلك قصاصات/نسخ resized.
5. إثبات IDs على مستوى النبات/الكرمة/الصف/القطعة/الجلسة وربط الصور به.
6. توليد manifest موثق مع license evidence وSPDX وsource lineage لكل صورة.
7. group-disjoint split manifest قابل لإعادة التشغيل مع checks.
8. مراجعة خبيرة مستقلة للتسميات، وGold masks ذات تقييم مزدوج.
9. تشغيل ablation (color vs shape vs fusion) أو أي تدريب جديد.

## 4. قرار Phase 0
**NO-GO للتدريب الجديد حالياً.** الإضافة المكتملة هنا هي تدقيق metadata المنشور لـGVLiD على كل الصفوف، مع تقرير التوثيق/حدود الاستخدام لـExpertized. هذا لا يغلق بوابة Phase 0، لأن فحص archive file-level، إثبات IDs، التكرار والتداخل، ومراجعة expert/Gold masks ما زالت مفتوحة.

### الخطوة العملية التالية
استعادة ملفات الأرشيف الأصلية عبر تنزيل مباشر من Mendeley (من جهاز/حساب يستطيع الوصول) أو نسخة موثوقة موجودة في Drive/Box/GitHub artifacts؛ بعدها استخراج metadata/manifests وhashes قبل التدريب. عند استلام archive، يتم رفع سجل البيانات فقط إلى GitHub، مع إبقاء الصور الكبيرة في Drive/Box حسب سياسة مصدر الحقيقة.

## Sources checked
- Mendeley GVLiD V5: https://data.mendeley.com/datasets/wkymf8bhcg/5
- Hugging Face GVLiD viewer: https://huggingface.co/datasets/Project-AgML/gvlid_grapevine_leaf_disease
- GVLiD paper: https://pmc.ncbi.nlm.nih.gov/articles/PMC13490563/
- Mendeley Expertized V2: https://data.mendeley.com/datasets/3dr9r3w3jn/2
- Expertized PubMed: https://pubmed.ncbi.nlm.nih.gov/37383825/
- Expertized Data in Brief: https://doi.org/10.1016/j.dib.2023.109230

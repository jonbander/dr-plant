# إغلاق حزمة العمل الحالية — Dr.Plant Phase 0
التاريخ: 2026-12-08  
الفرع: `research/multi-crop-architecture-v1-2026-12-07`

## قرار الإغلاق
**تم إغلاق حزمة العمل الهندسية/التوثيقية الحالية بحالة BLOCKED / NO-GO. لم تُغلق بوابة الاعتماد العلمي Phase 0.**

هذا إغلاق إداري واضح للجهد المنفذ حالياً، وليس إعلاناً بأن بيانات Gold أو المراجعة البشرية أو التدريب قد اكتملت. لا نترك حالة المهمة ملتبسة، ولا نتجاوز شروط سلامة النموذج.

## مخرجات العمل المنجزة
- بنية متعددة المحاصيل موثقة؛ العنب أول بوابة بحثية، وليس نطاق Dr.Plant النهائي.
- سجل المحاصيل، سجل القرارات، خريطة labels المرشحة، Data Card وColab notebook محفوظة.
- مفتاح Dryad الفرنسي (284 group entries وفق التدقيق السابق) مُودع في الفرع.
- أدوات تحضير عينة 150، واجهة مراجعة الأقنعة، مدقق splits واختباراتهم موجودة.
- تقرير حالة Phase 0 موحد في `PHASE0-STATUS-AR.md`.
- اختبار Python في آخر فحص على Box: 25/25 passed.
- GitHub branch مقارنة مع main: ahead 30 commits، behind 0 وقت آخر مقارنة؛ لا merge إلى main.

## ما لا يجوز تدوينه كمنجز
- Dryad image archive لم يُنزّل: واجهة API metadata متاحة، لكن byte-download يتطلب bearer token؛ تنزيل archive وindividual file endpoints أعاد 401، stream endpoint أعاد 403. Dryad توضح أن anonymous API access لا يسمح بتنزيل file bytes.
- لا manifest فعلي للدفعة المختارة 150 صورة ولا استخراج تحقق SHA في هذه الحزمة.
- Gold masks المقبولة: 0.
- مراجعتان بشريتان مستقلتان وخبير adjudication: لم تتم.
- split biologically group-disjoint معتمد: لم يتم.
- مقارنة color-only/shape-only/fusion: لم تتم في هذه الحزمة.
- تدريب جديد أو تغيير weights أو تشغيل model production: لم يتم.

## لماذا الحالة BLOCKED
تنزيل الأرشيف يحتاج Dryad bearer token لحساب Dryad/ORCID؛ لا توجد جلسة مصادقة صالحة في Box الحالي. وأعمال التحديد والرسم والمراجعة الخبيرة لا يمكن ادعاء إتمامها آلياً أو اختلاقها. كما أن Tardif Esca V2 الموجود في Box يخضع لتدقيق سابق يبين غياب site/vine/session provenance وتضارب labels وduplicate candidates؛ لذلك لا يصلح كبديل معتمد لتجاوز البوابة.

## شرط إعادة فتح العمل
أعد فتح هذا المسار عند توفر Dryad bearer token صالح أو archive bytes محلياً، أو عند توفير صور ومعلومات provenance/review من مصدر آخر مرخص. حينها استكمل extraction، independent annotation، expert review، leakage review وgroup split؛ ثم اسمح بالتجارب البحثية فقط بعد تحقق gate. الإنتاج يظل disabled إلى أن تمر gates الخاصة به منفصلة.

## حماية الإنتاج
`public/models/plant-disease/manifest.json`: `enabled:false`, `reviewStatus:candidate`; `labels.json` فارغ. هذا القرار لا يغيّر أي weights أو labels إنتاجية.

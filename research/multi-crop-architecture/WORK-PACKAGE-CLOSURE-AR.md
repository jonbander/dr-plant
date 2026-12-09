# إغلاق حزمة العمل الحالية — Dr.Plant Phase 0
التاريخ: 2026-12-08  
الفرع: `research/multi-crop-architecture-v1-2026-12-07`

## تحديث بعد استلام key.csv — 2026-12-09

تم استلام الملف الكامل وإعادة تدقيقه: 2,550 سجلّاً، 2,550 مفتاح موقع كرمة فريداً، 284 موقعاً فرنسياً، و145 قيمة `dvit` أساسية ضمن المواقع الفرنسية. بصمة الملف تطابق البصمة المسجلة في بطاقة البيانات. حُفظ تقرير التدقيق في `DRYAD-KEY-AUDIT-2026-12-09-AR.md`، وصُححت صياغة عدد المواقع مقابل عدد معرفات dvit. هذا يغلق بند استلام/تدقيق المفتاح فقط؛ لا يوفّر صور الأرشيف ولا بيانات المصادقة اللازمة لتنزيله.

## قرار الإغلاق
**تم إغلاق حزمة العمل الهندسية/التوثيقية الحالية بحالة BLOCKED / NO-GO. لم تُغلق بوابة الاعتماد العلمي Phase 0.**

هذا إغلاق إداري واضح للجهد المنفذ حالياً، وليس إعلاناً بأن بيانات Gold أو المراجعة البشرية أو التدريب قد اكتملت. لا نترك حالة المهمة ملتبسة، ولا نتجاوز شروط سلامة النموذج.

## مخرجات العمل المنجزة
- بنية متعددة المحاصيل موثقة؛ العنب أول بوابة بحثية، وليس نطاق Dr.Plant النهائي.
- سجل المحاصيل، سجل القرارات، خريطة labels المرشحة، Data Card وColab notebook محفوظة.
- مفتاح Dryad الفرنسي محفوظ كـ284 موقع كرمة فريداً؛ التدقيق الجديد يميزها عن 145 قيمة dvit أساسية فقط.
- أدوات تحضير عينة 150، واجهة مراجعة الأقنعة، مدقق splits واختباراتهم موجودة.
- تقرير حالة Phase 0 موحد في `PHASE0-STATUS-AR.md`.
- اختبار Python في آخر فحص على Box: 28/28 passed (بعد إضافة اختبارات مصادقة Dryad).
- GitHub branch مقارنة مع main: ahead 30 commits، behind 0 وقت آخر مقارنة؛ لا merge إلى main.

## ما لا يجوز تدوينه كمنجز
- Dryad image archive لم يُنزّل: واجهة API metadata وملفات dataset الوصفية متاحة علناً، لكن تنزيل file bytes يتطلب bearer token. endpoint الرسمي `/api/v2/files/{id}/download` أعاد 401 بلا token. endpoint القديم `/downloads/file_stream/314849` أعاد 403. توثيق Dryad الرسمي يحدد إنشاء Dryad account عبر ORCID ثم إنشاء API account من صفحة My account؛ صلاحية الرمز 10 ساعات.
- لا manifest فعلي للدفعة المختارة 150 صورة ولا استخراج تحقق SHA في هذه الحزمة.
- Gold masks المقبولة: 0.
- مراجعتان بشريتان مستقلتان وخبير adjudication: لم تتم.
- split biologically group-disjoint معتمد: لم يتم.
- مقارنة color-only/shape-only/fusion: لم تتم في هذه الحزمة.
- تدريب جديد أو تغيير weights أو تشغيل model production: لم يتم.

## لماذا الحالة BLOCKED
تنزيل الأرشيف يحتاج Dryad API account مرتبطاً بحساب Dryad الذي يُنشأ/يُسجّل عبر ORCID؛ لا توجد جلسة مصادقة أو API credentials صالحة في Box الحالي. عالجنا جانب الكود: أضيف `scripts/research/dryad_auth.py` لدعم Bearer token أو OAuth client credentials، وحُدّثت سكربتات التنزيل إلى نقاط Dryad الرسمية، وأضيف إدخال مخفي للبيانات في Colab. اختبارات المصادقة الثلاثة نجحت ضمن 28 اختباراً. بقيت خطوة الحساب نفسها خارج صلاحياتنا الحالية، لذلك لم يبدأ نقل 2.32 GB ولم تُستخرج الصور. وأعمال التحديد والرسم والمراجعة الخبيرة لا يمكن ادعاء إتمامها آلياً أو اختلاقها. كما أن Tardif Esca V2 الموجود في Box يخضع لتدقيق سابق يبين غياب site/vine/session provenance وتضارب labels وduplicate candidates؛ لذلك لا يصلح كبديل معتمد لتجاوز البوابة.

## شرط إعادة فتح العمل
الخطوة الوحيدة المطلوبة لفتح التنزيل: تسجيل الدخول إلى https://datadryad.org/account عبر ORCID، إنشاء API account من My account، ثم تزويد بيئة Box/Colab بـ `DRYAD_API_TOKEN` أو `DRYAD_CLIENT_ID` و`DRYAD_CLIENT_SECRET` (لا تُرفع إلى GitHub ولا تُرسل في المحادثة). بعد ذلك أصبحت سكربتات التنزيل جاهزة لاستخراج العينة والتحقق من SHA-256. أو يمكن توفير archive bytes محلياً من مصدر مرخص. حينها استكمل extraction، independent annotation، expert review، leakage review وgroup split؛ ثم اسمح بالتجارب البحثية فقط بعد تحقق gate. الإنتاج يظل disabled إلى أن تمر gates الخاصة به منفصلة.

## حماية الإنتاج
`public/models/plant-disease/manifest.json`: `enabled:false`, `reviewStatus:candidate`; `labels.json` فارغ. هذا القرار لا يغيّر أي weights أو labels إنتاجية.
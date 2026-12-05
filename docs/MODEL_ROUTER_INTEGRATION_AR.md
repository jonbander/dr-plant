# Dr.Plant — بنية موجّه النماذج وحالة الدمج

## ما تم تنفيذه

- أضيف `src/services/modelRouter.ts` كسجلّ صريح للنماذج المتخصصة وقرار اختيار قابل للاختبار.
- أُسجل Grape Fusion V1 (خمسة فئات، 160×160، ONNX) كخبير عنب بحثي، ويُفضّل على PlantVillage العام للعنب مع إبقاء البديل مستقلاً.
- أضيف `src/services/unifiedExpertEngine.ts` لتشغيل الخبير المختار والبدائل المسجلة كلٌّ على حدة، وحفظ هوية كل مخرج وحالة كل خبير؛ لا تصويت ولا متوسط احتمالات ولا خلط تسميات. فشل خبير لا يوقف بقية الخبراء.
- رُبط مسار البحث في `analyzePlantOffline` بمحرك الخبراء الموحد، ويعرض مخرجات الخبراء منفصلة ضمن ملاحظات الفحص عند تفعيل opt-in البحثي.
- الموجّه لا يخلط logits أو الأوزان أو المقاييس بين نماذج ذات تصنيفات مختلفة.
- المحصول غير المحدد أو غير المدعوم يؤدي إلى الامتناع والعودة إلى الفحص اللوني الحالي.
- سياق `lemon` يفضّل Lemon V3، بينما سياق الحمضيات العام يفضّل Citrus Field V3. لا توجد نتيجة مشتركة بينهما.
- النماذج البحثية محجوبة افتراضياً. لا يمكن تفعيلها إلا عبر `allowResearchModels: true` في مسار بحثي صريح، وحتى عندها يبقى ملف الإنتاج الحالي معطلاً.
- رُبط مسار `analyzePlantOffline` بالموجّه وبخدمة ONNX مع تمرير `ModelRoute` المحدد صراحةً؛ لم يعد المصنف يسقط إلى manifest الإنتاج العام عند اختيار نموذج بحثي.
- أصبحت caches الخاصة بالـ manifest والتسميات والجلسات مفهرسة بـ `modelId`، لا بمتغيرات عالمية مشتركة بين النماذج.
- يحلّ كل route مسار ONNX المضمّن، ملف التسميات، ملف `.onnx.data` المنفصل عند وجوده، وحجم/طريقة الإدخال الفعلية. أصول المتصفح ومسارات التسميات المتوافقة مع التطبيق غير موجودة حالياً، لذلك يرفض المصنف التشغيل برسالة blocker واضحة.
- أضيف ONNX Runtime Web WASM-only v1.31.1 كحزمة محلية مطابقة (JS + MJS + WASM) تحت `public/vendor/onnxruntime/`؛ لا يعتمد المسار على CDN.
- جرى تجهيز أربعة runtime bundles منفصلة في `public/models/research-experts/`: Grape Fusion V1، Citrus Field V3، Lemon V3، PlantVillage Full V2. كل manifest يحمل `reviewStatus=candidate` ويعرض labels مصدرية مع `evidenceStatus=reference_only`؛ لا توجد خرائط مرضية مؤكدة أو عتبات معايرة.
- تم اختيار PlantVillage ONNX إصدار 128px المتوافق مع `metrics.json` (التدريب الموثق 128×128)، بعدما كشف تشغيل المتصفح أن ملف ONNX الآخر يطلب 224×224.
- أضيف opt-in واضح داخل شاشة الفاحص لتشغيل خبراء البحث على الجهاز. أول فحص يحتاج تنزيل نحو 40 MB، ثم Workbox CacheFirst يخزن ملفات ONNX وWASM/MJS لتشغيل لاحق دون اتصال؛ هذه سياسة التخزين موضوعة في Service Worker production build.
- محرك الخبراء يشغّل جلسات ONNX بالتتابع لا بالتوازي لتقليل ذروة الذاكرة على الهاتف.
- تم إصلاح SVG data URI لعينات التطبيق (ترميز UTF-8/percent encoding)، وتمرير cropId الخاص بالعينة بشكل مباشر؛ كان اختيار العينة يرسل SVG خاماً ويعتمد على state لم تتحدث بعد.

## عقود النماذج الموجودة

| النموذج | الفئات | الإدخال | إعادة التحجيم | الحالة |
|---|---:|---|---|---|
| PlantVillage V2 | 38 | NCHW، RGB، ImageNet | stretch | `research_only` |
| Lemon V3 | 18 | NCHW، RGB، ImageNet، 128×128 | stretch | `research_only` |
| Citrus Field V3 | 4 | NCHW، RGB، ImageNet، 160×160 | stretch | `research_only` |
| NGLD V5 | 4 | PyTorch research checkpoint | غير قابل للتشغيل بالمتصفح حالياً | خارج التطبيق |

تم الاحتفاظ بنسخ `.onnx` المنفصلة وملفات `.onnx.data` ونسخ embedded دون حذف. لا يُعد وجود ملف ONNX اعتماداً للإنتاج.

## فحص بصمة Lemon V3

تم تشغيل `python3 scripts/validate_model_artifacts.py`. نجح الفحص، والبصمة المسجلة الحالية لملف `results/lemon-v3/best-model.pt` تطابق الملف الموجود في الفرع. لا يوجد استبدال عشوائي للأوزان ولا تعديل بصمة بلا تحقق. سجلّ النموذج والعقود ونتيجة ONNX محفوظة مع الأصول؛ النسخ السابقة بقيت في تاريخ Git.

## ما تم إثباته

- فحص SHA-256 للأصول المسجلة: ناجح.
- تطابق عدد الفئات مع العقود: ناجح لـ Lemon V3 وCitrus Field V3.
- تحقق مستقل مسجل من تطابق Torch/ONNX موجود في `results/*/onnx-validation.json` للأصول البحثية، وليس اختباراً ميدانياً سورياً.
- اختبار TypeScript: **48 ناجحاً، 0 فاشل**.
- فحص TypeScript: ناجح.
- بناء Vite/PWA: ناجح.
- ملف production manifest ما زال `enabled: false` وملف التسميات فارغاً عمداً إلى أن تكتمل بوابة الاعتماد.

## ما لم يُدعَ أنه منجز

**أصبح ONNX inference يعمل فعلياً في Chrome السحابي على عينات التطبيق (دليل تشغيل هندسي، لا تقييم دقة).** اختبار عينة العنب شغّل Grape Fusion وPlantVillage بنجاح، واختبار عينة الحمضيات شغّل Citrus Field وLemon وPlantVillage بنجاح؛ المخرجات ظهرت `candidate_only` منفصلة. لا يعني ذلك أن أسماء الفئات صحيحة في صور الحقول، ولا يمثل اختبار Android أو تحققاً حقلياً. لا تزال خرائط المرض إلى IDs التطبيق غير معتمدة، والlabels `reference_only`، والمعايرة والاختبار المستقل وخبير موثق والتحقق الساحلي مطلوبة. لم تتم إضافة أي نموذج إلى `public/models/plant-disease/` أو تفعيله للإنتاج؛ manifest الإنتاج بقي `enabled=false` وlabels فارغة.

ما يزال التحقق الفعلي من Android، وقياس الذاكرة والزمن على أجهزة ممثلة، واختبار الصور الحقلية المستقلة، واختبار fallback/rollback على حزمة مفعّلة، أعمالاً لاحقة قبل أي ترقية.

## تكامل محرك الخبراء الموحد — 5 كانون الأول 2026

- أضيف اختبار `src/services/unifiedExpertEngine.test.ts` يغطي التشغيل المستقل للخبراء، حفظ هوية المخرج، حجب التشغيل في الإنتاج، وعزل فشل خبير.
- التحقق على Box بعد التعديل: 60 اختباراً ناجحاً، TypeScript ناجح، وبناء Vite/PWA ناجح.
- تحقق browser inference فعلياً على Chrome السحابي لعينتي العنب والحمضيات كما هو موثق أعلاه؛ لا يثبت ذلك تشغيل Android أو تقييم الدقة الحقلي.
- اختبار PWA production build يثبت وجود قواعد CacheFirst للملفات الكبيرة، لكن اختبار انقطاع الشبكة الفعلي لم يُنفذ بعد.

## تشغيل الاختبارات

```sh
python3 scripts/validate_model_artifacts.py
./node_modules/.bin/tsx --test src/services/leafScreening.test.ts \
  src/services/symptomTriage.test.ts \
  src/services/grapeDownyMildewRisk.test.ts \
  src/services/onnxDiseaseClassifier.test.ts \
  src/services/modelRouter.test.ts \
  src/services/exportService.test.ts
./node_modules/.bin/tsc --noEmit
./node_modules/.bin/vite build
```


## تصحيحات مراجعة التقريرين — 26-11-2026

- عولج ترتيب اختيار الحمضيات: عند غياب سياق النوع الفرعي، يتقدم Citrus Field V3 كمتخصص حقلي على PlantVillage V2 العام؛ وعند تمرير `modelContext: 'lemon'` يتقدم Lemon V3. يبقى PlantVillage مرجعاً عاماً/احتياطياً ولا يختلط فضاؤه التصنيفي مع المتخصصين.
- أضيف `modelContext` الاختياري إلى مدخل الفحص لتمرير سياق الليمون صراحةً عندما توفره واجهة الاستخدام. عدم تمريره لا يفعّل أي نموذج بحثي.
- أضيف فحص تطابق عدد التسميات مع `classCount` في عقد كل route، ورفض ملفات التسميات ذات المعرفات المكررة قبل تنفيذ النموذج.
- لم تتم إضافة NGLD V5 إلى مسار المتصفح لأنه لا يملك حزمة ONNX تشغيلية موثقة في التدقيق.
- لم تتغير بوابة الإنتاج: `manifest.enabled` ما زال `false`، وكل routes الحالية `research_only` وربط التسميات `missing`. هذا الإصلاح يحسن سلامة التوجيه والتحقق، ولا يعني أن أي نموذج أصبح يعمل أو أنه تم التحقق منه على الساحل السوري.
- تحديث توافق البناء: Vite 8 يتطلب esbuild ضمن `^0.27.0 || ^0.28.0`؛ تم رفع اعتماد esbuild المباشر إلى `^0.27.7` لتجنب تعارض تثبيت الاعتماديات.

التحقق المحلي بعد التصحيح: `validate:knowledge` ناجح (12 مرضاً، 14 مجموعة بيانات)، TypeScript ناجح، 48 اختباراً ناجحاً، وبناء Vite/PWA ناجح. بقي تحذير Vite غير مانع متعلق باستخدام `__dirname` في `vite.config.ts`.
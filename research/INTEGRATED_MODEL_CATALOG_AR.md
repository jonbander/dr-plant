# Dr.Plant — كتالوج موحّد للأصول والنماذج البحثية

**تاريخ الجرد:** 2026-12-05  
**الفرع:** `integration/research-model-catalog-2026-12-05`  
**الغرض:** نقطة مرجعية واحدة للأوزان والتجارب والعقود، لا تفعيل إنتاجي ولا دمج حسابي للأوزان.

## القرار الهندسي

لا يجوز دمج أوزان النماذج المختلفة في ملف واحد أو متوسط logits بينها؛ فهي تتعلم مهاماً ومساحات تسميات مختلفة. الدمج الصحيح هو **نظام خبراء موجّه (Model Router)** يحتفظ بكل نموذج مستقلاً، ويختار النموذج بحسب المحصول والسياق، ويعيد «غير محسوم» عند غياب نموذج أو دليل كافٍ.

يوجد بالفعل تنفيذ أولي لهذا المبدأ في `src/services/modelRouter.ts` و`src/services/onnxDiseaseClassifier.ts`. لكن توثيق الدمج الحالي يصرّح بأن **لا نموذج من النماذج المتخصصة الثلاثة ينفذ فعلياً من التطبيق حتى الآن**: مسارات الأصول غير منشورة كأصول متصفح، وخرائط labels إلى معرفات أمراض التطبيق غير موثقة. لذلك لا ندّعي أن التطبيق صار يشغّلها.

## جرد الأصول الفعلية على main

| الأصل | ملفات أوزان/تشغيل موجودة | النتيجة المسجلة | الاستخدام الصحيح الآن |
|---|---|---|---|
| PlantVillage Full V2 | `results/multicrop-plantvillage-v2/model-output-refined/*.onnx` و`best-model.pt` وcheckpoint | Accuracy 89.36% / Macro-F1 86.68% وفق سجل النماذج | خط أساس عام من صور مضبوطة؛ ليس حقلياً |
| GVLiD V5 Esca/Healthy | `results/gvlid-v5-clean-2class/*.onnx` و`best-model.pt` | Accuracy 99.43% / Macro-F1 99.29% على 175 صورة اختبار من تقسيم vineyard-disjoint | مرشح بحثي ثنائي خاص بالمصدر الهندي؛ لا تعميم سوري |
| Citrus Field V3 | `results/citrus-field-v3/*.onnx`, `best-model.pt`, checkpoint | Accuracy 86.57% / Macro-F1 85.76% على 134 صورة | نتيجة تاريخية فقط؛ تدقيق لاحق كشف تكرارات وتسرب مجموعات شجر، ويجب إعادة التقسيم والتدريب |
| Lemon V3 | `results/lemon-v3/*.onnx`, `best-model.pt`, checkpoint | Accuracy 72.06% / Macro-F1 67.46% على 2,638 صورة | تقسيم على مستوى الصورة لا البستان؛ مرشح بحثي معطّل |
| Grape 5-class fine-tune candidate | `results/grape-morphology-fusion-2026-11-26/*.onnx`, `.pt` وteacher checkpoint | Validation Accuracy 70.63% / Macro-F1 65.32% على 412 صورة؛ لا اختبار تاريخي مستقل للمرشح | مرشح بحثي؛ وسوم مجلدات غير مراجعة خبيرة ولا معرفات مزرعة/نبات/جلسة |
| NGLD V5 | `results/ngld-v5/model-output/*.pt` | Accuracy 74.06% / Macro-F1 66.93% في السجل البحثي | استكشافي؛ لا توجد حزمة ONNX متصفح موثقة |
| Multi-Fruit V1 | `results/multi-fruit-v1/model-output/*.pt` | Accuracy 65.96% / Macro-F1 63.89% | فئات ومحاصيل غير متجانسة؛ لا يدمج مع مصنفات متخصصة |
| PlantVillage V1/V2 archive | `results/archive/**` و`results/multicrop-plantvillage-v1/**` | سجلات تدريب ومقاييس وأوزان مؤرشفة | احتفاظ وإعادة إنتاج، لا اختيار افتراضي |
| Plasmopara V2 | `results/plasmopara-v2-exploratory-2026-11-25/**` | Accuracy 73.81% / Macro-F1 73.79% في سجل النماذج | اختبار صغير واستكشافي؛ لا يعتمد تشخيصاً |

**تنبيه أرقام:** سجل Lemon الأقدم يحتوي قيماً متعارضة؛ الرقم المرجعي لهذا الجرد هو ملف `results/lemon-v3/metrics.json` الحالي: 72.06% و67.46%، وحالة التقسيم فيه `exploratory_image_level_split_non_independent`.

## مورفولوجيا الورقة والتشوه

- `data/vitis-morphology/` يحتوي manifests ومقاييس وModel Card لتجربة تصنيف 14 صنفاً؛ هذه ليست مهمة تشخيص مرض.
- `results/vitis-morphology-v2-2026-11-27/` يحتوي نتائج فصل الورقة والميزات والمقارنات، ولا يحتوي أوزان نموذج مورفولوجيا موزعة.
- مقارنة Dryad: الشكل الهندسي وحده Macro-F1 20.58%؛ الصورة الكاملة CNN 59.43%؛ قصاصة الورقة CNN 64.98%؛ القصاصة + السمات الهندسية 65.10%. لا توجد مقارنة لون-فقط مكافئة ضمن هذه التجربة، ولا تثبت النتائج كشف المرض أو التشوه.
- مرشح العنب الخماسي المصدّر إلى ONNX ليس نموذج مورفولوجيا خالصاً. أظهر اختبار HOG/LBP/سمات القناع أن دمجها لم يتفوق على المعلم؛ لا يُقدّم كتحسن معتمد.
- أقنعة Dryad الآلية ليست Gold Masks مراجعة؛ سجل Gold Masks يجب أن يظل مرجع حالة الاعتماد.

## تكامل التطبيق الحالي

- موجّه النماذج موجود في `src/services/modelRouter.ts`، ويحتفظ بمساحات labels منفصلة ولا يخلط logits.
- المصنف المحلي موجود في `src/services/onnxDiseaseClassifier.ts`، ويشترط عقد manifest وملفات labels ومعرفات أمراض متوافقة.
- اختبارات الموجّه تمنع اختيار نموذج بحثي افتراضياً.
- `public/models/plant-disease/manifest.json` يبقى `enabled: false`، و`labels.json` يبقى `[]`.
- لذلك هذه الحالة **كتالوج + موجّه اختياري محجوب**، وليست تشغيل نماذج من داخل التطبيق. لا تنسخ ملفات الأوزان إلى مجلد الإنتاج ولا تفعّلها قبل استيفاء الشروط.

## بوابة الترقية الإلزامية لكل خبير

1. إثبات provenance والترخيص وSHA-256 لكل وزن وملف labels.
2. مطابقة preprocessing بدقة: الحجم، RGB، layout، normalization، resize، وONNX external data.
3. مراجعة خبير موثقة للوسوم وربط كل فئة بمعرف التطبيق؛ لا استنتاج معرفات من اسم المجلد.
4. تقسيم مستقل حسب النبات/الكرمة ثم المزرعة/الموقع/جلسة التصوير، مع تدقيق exact وperceptual duplicates.
5. اختبار حقلي مستقل على الساحل السوري، مع مقاييس per-class وMacro-F1 وBalanced Accuracy وconfusion matrix.
6. معايرة الثقة وقياس unknown/OOD والامتناع، لا مجرد softmax threshold.
7. اختبار Android فعلي للزمن والذاكرة والحرارة وحالات فشل التحميل، ثم موافقة صريحة قبل الإنتاج.

## خطة التنفيذ التالية

**أولاً — حزمة استدلال بحثية آمنة:** إصلاح مسارات runtime لتشير إلى ملفات بحثية ثابتة، وإضافة manifests منفصلة تحت `public/research-models/` عند استيفاء مطابقة العقود فقط؛ لا تفعيل production manifest.

**ثانياً — إعادة تدقيق Citrus Field V3:** إعادة بناء split خالٍ من تداخل الأشجار والـ near-duplicates، ثم إعادة التدريب/التقييم قبل الاحتفاظ برقم 86.57% كمرجع.

**ثالثاً — حسم خبير العنب:** الاحتفاظ بمرشح الخمس فئات كمرشح بحثي، واستكمال مراجعة الوسوم ومصدر الصور، ثم اختبار مستقل. لا نكرر دمج HOG/LBP قبل وجود فرضية وقياس واضحين.

**رابعاً — اختبار تكامل موحد:** تشغيل اختبارات عقود الأصول والموجّه وONNX، ثم Android، لكل خبير منفصلاً. لا ensemble إلا إذا أثبتت تجربة paired ablation تحسناً على بيانات مستقلة.

## روابط المصدر

- [Model Router](../src/services/modelRouter.ts)
- [ONNX classifier](../src/services/onnxDiseaseClassifier.ts)
- [Model Router integration report](../docs/MODEL_ROUTER_INTEGRATION_AR.md)
- [Research model registry](../docs/RESEARCH_MODEL_REGISTRY_AR.md)
- [Lemon V3 metrics](../results/lemon-v3/metrics.json)
- [Citrus Field V3 metrics](../results/citrus-field-v3/metrics.json)
- [GVLiD V5 metrics](../results/gvlid-v5-clean-2class/metrics.json)
- [Grape fusion model card](../results/grape-morphology-fusion-2026-11-26/MODEL-CARD-AR.md)
- [Morphology V1 record](../research/morphology-v1/README-AR.md)
- [Gold Masks review](../research/gold-masks-review.md)

---
**حالة هذا المستند:** جرد توثيقي على فرع تكامل بحثي. لا يغيّر التطبيق أو الأوزان أو بوابة الإنتاج، ولا يزعم أن التدريب أو تشغيل النماذج تم في هذا التغيير.

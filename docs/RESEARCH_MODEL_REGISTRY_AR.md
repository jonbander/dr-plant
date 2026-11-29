# سجل النماذج والأدلة البحثية — Dr.Plant

**التاريخ:** 25 تشرين الثاني 2026
**الحالة العامة:** لا يوجد حالياً نموذج تشخيص إنتاجي مفعّل في التطبيق.

هذا السجل يجمع نتائج التجارب المفيدة، لكنه لا يدمج أوزان النماذج المختلفة ولا يحوّل مقاييسها إلى دقة موحّدة. كل نموذج يتعلم مهمة وتصنيفات ومجال صور مختلفاً؛ لذلك لا يجوز التصويت بينها أو أخذ متوسط نتائجها.

## النماذج التي تستحق الاحتفاظ بها كخطوط أساس بحثية

| التجربة | المهمة | الصور | دقة الاختبار | Macro-F1 | التفسير |
|---|---|---:|---:|---:|---|
| PlantVillage Full V2 | أمراض أوراق محاصيل متعددة، 38 فئة | 54,304 | 89.36% | 86.68% | خط أساس قوي داخل مصدره؛ صور مضبوطة وليست حقول الساحل السوري |
| GVLiD V5 — Esca/Healthy | إيسكا مقابل سليم | 1,323 | 99.43% | 99.29% | تقسيم بحسب الكرمات؛ نتيجة مرتفعة جداً لكنها خاصة بالمصدر وتحتاج تكراراً مستقلاً |
| Citrus Field V3 | أعراض أوراق الحمضيات، 4 فئات | 610 | 86.57% | 85.76% | تقسيم بحسب الشجرة؛ بستان واحد في المغرب |
| NGLD V5 | أمراض أوراق العنب، 4 فئات | 2,389 | 74.06% | 66.93% | تجميع بالتشابه البصري؛ لا توجد هوية بيولوجية مستقلة للكرمة/الموقع |
| Plasmopara V2 | مريض/سليم، ثنائي | 280 | 73.81% | 73.79% | اختبار صغير وتقسيم صوري عشوائي مع تضارب EXIF/المصدر |
| Lemon V3 | أمراض وآفات أوراق الليمون، 18 فئة | 17,586 | 72.06%* | 67.46%* | تقسيم على مستوى الصورة فقط؛ المجال مختلف عن الحقول السورية |
| Multi-Fruit V1 | حالة/مرض/آفة لأوراق فواكه متعددة | 2,308 | 65.96% | 63.89% | فئات غير متجانسة؛ لا يُعامل كتصنيف أمراض موحّد |
| PlantVillage subset V1 | 38 فئة | 2,660 | 79.08% | 78.30% | خط أساس أقدم، حل محله الإصدار الكامل |

\* قيم Lemon مأخوذة من ملف `results/lemon-v3/metrics.json` الحالي. ملف المقارنة الأقدم يعرض 71.27% و66.34%؛ يجب حسم اختلاف النسخ قبل اعتماد أي رقم خارجي.

## ما الذي نجمعه فعلياً في Dr.Plant؟

1. **المعرفة والأدلة:** مصادر الأمراض، وصف الأعراض، التشابهات والاختلافات، حدود كل مصدر، وسجل الترخيص.
2. **المورفولوجيا:** شكل الورقة، الالتفاف والتجعد والتشوه، الحواف، نسيج السطح، العروق، وتوزيع الاصفرار/الاخضرار. تبقى الأعراض المرئية منفصلة عن إثبات السبب.
3. **النماذج البحثية:** تبقى منفصلة حسب المحصول والمهمة ومجال الصور، مع بطاقات النموذج ومقاييس كل تجربة.
4. **الامتناع عن التخمين:** عند غياب دليل كافٍ أو اختلاف المجال، النتيجة الصحيحة هي «غير محسوم/صورة غير كافية» وليس إجبار النموذج على اختيار مرض.

## مجموعات لا تدخل التدريب حالياً

- **FieldVitis V2 — 555 صورة:** الترخيص CC BY 4.0 مؤكد، لكن مصدر كل صورة الأصلي غير مربوط، ولا توجد معرفات كرمة/موقع/جلسة، وبيانات EXIF مرتبطة بقوة بالفئة. راجع `data/fieldvitis-v2-audit/README-AR.md`.
- **ESCA Mendeley V1 — 1,770 صورة:** الكاميرا مفصولة تماماً بين فئتي Esca وHealthy؛ التدريب سيعرّض النموذج لتعلم نوع الكاميرا.
- **Citrus Zenodo V1 — 1,944 صورة:** لا يوجد ترخيص إعادة استخدام صريح في السجل، مع تكرارات ومعلومات مجموعات مستقلة غير كافية.

## بوابة الدمج في التطبيق

ملف التطبيق `public/models/plant-disease/manifest.json` يبقى `enabled: false` و`labels.json` فارغاً. لا تُفعّل أي أوزان قبل التحقق من ملف ONNX وترتيب الفئات والمعالجة المسبقة، ومراجعة خبير للتسميات، واختبار مستقل على صور حقول الساحل السوري بحسب الموقع والنبات وجلسة التصوير، ومعايرة الثقة وحدود الامتناع. لا تستخدم مخرجات النموذج لوصف مبيد أو جرعة.

## ملفات مرجعية

- السجل المنظم: `data/model-evidence-registry.json`
- تغطية التدريب: `docs/TRAINING_COVERAGE-2026-11-25.md`
- الأدلة التشخيصية: `docs/DIAGNOSTIC_EVIDENCE.md`
- بوابة النموذج: `public/models/plant-disease/README.md`


## تحديث النماذج والتقييمات — 29 تشرين الثاني 2026

### خط أساس العنب الخماسي ومرشح fine-tuning

- **المعلم الخماسي** (grape-leaf-health-mendeley-v1-five-class-baseline): MobileNetV3-Small على 2,574 صورة فريدة من مصدر Mendeley واحد، خمس فئات. اختبار المصدر: Accuracy 61.17% وMacro-F1 55.08%. التقسيم 1,647/412/515، مجمّع بصرياً بـpHash؛ لا توجد معرفات مزرعة/كرمة/موقع/جلسة، والوسوم موروثة من المجلدات.
- **مرشح fine-tuning** (grape-leaf-continual-finetune-candidate-2026-11-26): استكمال من المعلم مع الحفاظ على أوزانه؛ Validation Accuracy 70.63% وMacro-F1 65.32%. لم يُعد تحميل الاختبار التاريخي لهذا المرشح، لذلك لا توجد له نتيجة Test مستقلة.
- صُدّر المرشح إلى ONNX opset 17 واجتاز onnx.checker وتحقق تطابق PyTorch/ONNX Runtime على 412 صورة تحقق بنسبة 100%، وأقصى فرق logits نحو 0.0000523. هذا لا يعني اختبار Android أو اعتماد تشخيصي.
- لم يتفوق دمج السمات الهندسية HOG/LBP مع المعلم على المعلم، ولم يُعتمد. تجربة فصل أوراق Dryad قبل CNN حسّنت Macro-F1 على 100 صورة مضبوطة من 59.43% إلى 64.98%، لكن السمات الهندسية المضافة لم تضف تحسناً ذا معنى؛ المهمة تمييز أصناف وليست كشف مرض.

### تقييم الامتناع والمعايرة

- **GVLiD Esca/Healthy:** على 366 صورة لأمراض غير معروفة من مصدر خارجي، 26.8% صُنفت خطأً Esca عند العتبة الخام 0.5؛ AUROC لدرجة Esca = 0.624. القرار: فشل بوابة رفض الحالات غير المعروفة.
- **المعلم الخماسي:** Temperature Scaling بدرجة T=1.439 خفّض ECE من 0.120 إلى 0.057 وNLL من 1.043 إلى 0.966، دون تغيير Accuracy 61.17% أو Macro-F1 55.08%. المعايرة خاصة بالمصدر والتقسيم ولا تنتج عتبة عامة.
- لا توجد نتيجة تثبت رفضاً آمناً للأمراض غير المعروفة أو تحققاً حقلياً سورياً. تبقى جميع هذه النماذج بحثية.


## Citrus Field V3 split integrity — 29 November 2026

The historical source benchmark reports 86.57% accuracy and 85.76% Macro-F1 on a 134-image test split, but two audits failed: the 610-row pHash manifest has 5 near-duplicate pairs (1 cross-split, 1 cross-label), and the alternative 611-row partition audit reports 13 group-leakage conflicts across 14 tree groups. Keep the metrics as historical source results only. Rebuild a clean partition and rerun before acceptance; do not promote this model or use the score as Syrian-field evidence.

The curated GVLiD 1,323-image subset separately passed pHash review (1,323 unique hashes, no near-duplicate pairs). This does not erase the raw-source exact-duplicate audit: 446 groups/1,514 rows were quarantined before the curated subset was formed.


## Vitis Morphology V2 — negative fusion result (29 November 2026)

A 100-image, 59-vine-group, 14-cultivar paired experiment on controlled Dryad images found that automatic leaf cropping helped the cultivar task (Macro-F1 59.43% full image → 64.98% crop), but adding 38 geometric features changed Macro-F1 only to 65.10% (+0.12). Shape-only features scored 20.58%. This is not disease recognition, the masks are automatic candidates, and zero gold masks were reviewed. V2 has no distributable model weights; metrics, predictions, features and embeddings are in `results/vitis-morphology-v2-2026-11-27/`.

The Algeria morphology archive is a separate CC BY 4.0 declared reference candidate (477 images/eight varieties); its audited sample shows graph-paper backgrounds, no disease labels, and pseudo-masks only. Keep it reference-only.

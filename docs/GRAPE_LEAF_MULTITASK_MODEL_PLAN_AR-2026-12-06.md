# خطة تطوير Dr.Plant لتصنيف أوراق العنب وأعراض Esca — 2026-12-06

## القرار التنفيذي

لا ندمج كل الصور في مصنف مسطح واحد. لدينا مجموعتان مختلفتان ومتكاملتان:

1. **GVLiD V5 — الأوزان والـbaseline الموجود:** نحافظ على الـbackbone والأوزان الحالية ومجموعة 1,323 صورة Esca/Healthy ذات التقسيم vineyard-disjoint (مصدرية فقط، 28 مجموعة كروم). لا نعيد استيراد الـ2,154 سجل الخام المستبعد قبل حل تعارضات الوسوم والتكرار.
2. **Portela et al. (2026), Portugal — 5,267 لقطة أوراق RGB:** أفضل مرشح لتوسيع leaf-level classification إلى خمس فئات تشمل الورقة السليمة ظاهرياً وEsca والعفن الزغبي والبياض الدقيقي وحلم العنب. تم تنزيل النسخة 1024×1024 وتدقيقها سابقاً عبر GitHub Actions؛ MD5 وSHA-256 موثقان. كشف التدقيق 10 أزواج متطابقة بكسلياً (9 داخل الفئة وواحد متعارض بين Erineum Mite وHealthy) وزوجاً إضافياً قريباً غير متطابق. الأرشيف غير محفوظ حالياً في Box؛ إعادة التنزيل الحالية تستخدم HTTP Range بعد 504.
3. **Tardif et al. (2023), France — 1,483 صورة كرمة RGB:** أفضل مرشح لمهمة vine-level/multi-organ differential detection؛ يحتوي تشخيصاً ميدانياً على مستوى الكرمة ووسوم أوراق/أفرع/عناقيد، مع فئات Esca وFlavescence dorée وأعراض مربكة. نُزّل ودُقّق جزئياً، لكنه محظور للتدريب حتى حل موانع Phase 0.

المجموعة الإيطالية متعددة الأطياف تبقى مساراً منفصلاً. لا توجد أي موافقة على تدريب أو تغيير أوزان في هذه الخطة.

## 1. الحفاظ على الأوزان الموجودة

- تبقى أوزان GVLiD V5 والـbaseline الحالي محفوظة؛ لا نبدأ من الصفر.
- لا نخلط بيانات GVLiD الخام غير المحسومة مع المجموعة النظيفة ذات 1,323 صورة.
- نستخدم Portuguese/Tardif لتوسيع المهام والـdifferential coverage تدريجياً، مع heads منفصلة ومصدر-مميز.

## 2. مخرجات النموذج المقترحة

### A. Leaf appearance head

الفئات الموحدة على مستوى المظهر المرئي:

- visually_healthy_leaf — ورقة تبدو سليمة بصرياً، وليس إثباتاً لخلو الكرمة من المرض.
- esca_like_leaf_symptoms — نمط أعراض ورقية شبيه بـEsca.
- downy_mildew_like — نمط شبيه بالعفن الزغبي.
- powdery_mildew_like — نمط شبيه بالبياض الدقيقي.
- erineum_mite_like — نمط شبيه بحلم العنب.
- flavescence_doree_like — نمط ورقي شبيه بالفلavescence dorée.
- other_confounding_symptoms — أعراض مربكة/إجهادات أخرى.
- unknown_or_out_of_scope — غير معروف أو خارج تغطية البيانات.

**لا تُساوى الفئة other_confounding_symptoms مع healthy.** ولا تعني فئة Esca-like إثبات وجود الفطر في الخشب أو تأكيداً مخبرياً.

### B. Vine-level expert head

يبقى منفصلاً عن تصنيف الورقة:
- expert_field_Esca
- expert_field_FD
- expert_field_confounding_or_other
- unknown_or_not_expert_reviewed

يُدرّب فقط على labels التي تخص تشخيص الكرمة من مجموعة Tardif بعد مراجعة المصدر والـgroup IDs. لا ننسخ تشخيص الكرمة إلى كل ورقة في الصورة.

### C. Organ/detection heads

- Leaf symptom boxes: Esca-like / FD-like / confounding leaf.
- Shoot and bunch detection/segmentation: فقط حيث توجد annotation مناسبة في Tardif.
- لا تُعامل صورة ورقة قريبة من Portela كأنها تحتوي أفرعاً أو عناقيد.

### D. Optional context branch

مدخلات اختيارية عند توافرها فقط:
- cultivar (الصنف)
- vine age (عمر الكرمة)
- phenological stage (مرحلة النمو)
- date/season
- vineyard/site/block
- local weather and soil-water context

القواعد:
- missing = unknown، لا تخمين ولا تعويض بقيمة مرضية.
- السياق يعطي prior احتمالي ضعيف، ولا يتجاوز دليل الصورة.
- لا تُنقل معاملات فرنسا أو سويسرا إلى الساحل السوري دون معايرة محلية.
- لا يُستدل على نوع الفطر من صورة الورقة.

## 3. مواءمة مصادر البيانات

| المصدر | المهمة الأساسية | ما لا يجوز فعله |
|---|---|---|
| Portela 2026 Portugal | Leaf RGB five-class head + visually healthy baseline | قبول random-split 0.97 كدليل تعميم؛ تجاهل site/date confounding؛ اعتبار الصور المخفّضة عينات مستقلة |
| GVLiD V5 existing | Existing 1,323-image Esca/Healthy vineyard-disjoint baseline and retained weights | Do not reimport 2,154 excluded raw rows until 1,344 metadata conflicts and 446 duplicate groups are resolved |
| Tardif 2023 France | Vine expert head، leaf boxes، shoot/bunch tasks، FD/Confounder differentiation | تحويل CONF إلى healthy؛ نسخ vine label لكل ورقة؛ التدريب قبل حل label conflict/group IDs |
| Saccuti 2025 Italy | Separate multispectral research branch | خلط ستة نطاقات طيفية مع RGB phone model مباشرة |
| Epidemiology studies | Optional weak context and uncertainty calibration | إنشاء labels للصور من الطقس أو قوائم مناعة الأصناف |

## 4. بوابة البيانات قبل التدريب

### Portela Portugal — المطلوب عند توفر الأرشيف
1. تنزيل النسخة المحددة من Zenodo وحفظ DataCite metadata وlicense وarchive SHA-256.
2. جرد جميع الملفات: عدد الصور الأصلية والنسخ 1024، وأسماء المجلدات.
3. ربط 3000×3000 و1024×1024 كنسخ للصورة نفسها باستخدام SHA-256 وpHash وEXIF؛ لا تفصل النسخ بين splits.
4. استخراج EXIF timestamp/GPS عند وجوده، وربط الصور بأحد المواقع الأربعة وتواريخ الجمع.
5. إنشاء جدول class × site × date × cultivar-when-known.
6. اختبار ما إذا كانت الصور تحمل site/date shortcuts، وبناء site/date-disjoint test.
7. مراجعة عينة طبقية من الفئات، خصوصاً Esca/PM/Erineum والآفات المختلطة.
8. لا تُقبل نتائج المقال 0.9709 قبل اختبار مستقل حسب الموقع والتاريخ.

### Tardif France — المطلوب المتبقي
1. حل الصورة ذات التصنيف المتعارض M21/CONF+ وM21/FD.
2. تفسير labels: facteur confondant +، autre، *.
3. طلب أو استرجاع per-image block/vine/session IDs؛ لا نستنتجها من ترتيب الملفات.
4. مراجعة 67 pHash candidate pairs غير متطابقة SHA، وربط 36 مجموعة SHA مطابقة.
5. توثيق ألوان أقنعة segmentation ومراجعة اختصاصي مستقل.
6. اختبار التداخل مع ملفات Drive/Box غير المفهرسة.

## 5. تصميم التدريب بعد اجتياز Phase 0

- استخدام الـbackbone الخفيف والأوزان الموجودة في Dr.Plant، وعدم البدء من الصفر.
- إبقاء مصادر الصور في DataLoaders منفصلة مع source-aware sampling وmasking للـloss حسب المهمة؛ غياب annotation لا يعني negative.
- إضافة heads صغيرة متخصصة بدلاً من تحويل كل الفئات إلى classifier واحد.
- استخدام class-balanced sampling وloss calibration، مع تجنب oversampling الذي يكرر صور المصدر نفسه بين splits.
- اختبار cross-source: تدريب/تحقق على مصدر واختبار على مصدر آخر بعد مواءمة ontology؛ مع إبقاء source-held-out test منفصلاً.
- الحفاظ على unknown/abstain عند تضارب الأعراض أو انخفاض جودة الصورة.
- قياس macro-F1 وper-class recall وcalibration وfalse-positive rates، مع تقارير منفصلة حسب الموقع/التاريخ/الصنف.
- بعد ثبات الأداء فقط: ضغط/quantization واختبار latency وRAM على Android منخفض الموارد. لا نعتمد ConvNeXtV2/ViT بحجم ~30M parameters مباشرة كتطبيق هاتف.

## 6. قواعد قبول Esca

- المخرج من الصورة: Esca-like leaf symptoms، لا “تأكيد مرض Esca في الخشب”.
- لا تُعتبر ورقة خالية من الأعراض دليلاً على كرمة سليمة؛ أعراض Esca قد تتذبذب بين السنوات.
- لا يُستخدم الطقس أو الصنف كحكم حتمي.
- عند أعراض متداخلة أو فئة غير ممثلة: unknown/needs expert review.
- التحقق الحقلي في سوريا وعلى أصناف العنب المحلية شرط قبل أي ادعاء تشخيصي إنتاجي.

## 7. الحالة الحالية

- Portuguese dataset: resized archive 1024×1024 downloaded and integrity-verified via GitHub Actions; 10 exact duplicate pairs, one Erineum Mite/Healthy label conflict and one non-identical near pair recorded; archive not persisted in Box; current Range-chunk rerun underway.
- Tardif dataset: الأرشيف موجود في Box؛ ZIP وSHA وinventory وpHash/manifests موثقة؛ Phase 0 جزئية ومحظورة للتدريب.
- الأوزان وproduction manifests: لم تتغير.
- التدريب: لم يحدث.

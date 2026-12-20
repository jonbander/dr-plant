# Dr.Plant — بوابة التدريب الآلية (v1)

هذه البوابة تفصل بين **السماح بتجربة بحثية محدودة** وبين **اعتماد النموذج الهجين**. لا تعني `research_training_allowed=true` أن النموذج صالح للإنتاج أو أن تشخيصاته مؤكدة محلياً.

## حالات القرار

- `NO-GO`: أي نقص في بصمة الأصول أو التوقيع أو الترخيص أو مراجعة المصدر أو taxonomy أو استقلالية التقسيم أو متطلبات المهمة.
- `RESEARCH-GO`: اجتياز متطلبات Phase 0 للمجموعة/المهمة المحددة فقط. يسمح بتجربة بحثية قابلة لإعادة الإنتاج، وليس بتفعيل التطبيق أو نشر تشخيص.
- `HYBRID-ADOPTION-NO-GO`: الحالة الافتراضية بعد Phase 0. لا تتحول إلى GO إلا بعد تقرير Ablation مستقل يثبت فائدة الفروع، مع تحليل أثر وتباين البذور واختبار إحصائي مناسب على التنبؤات نفسها.

## الملفات التي يحددها profile

1. `delivery_manifest`: JSON يحوي `dataset_id`, `dataset_version`, `delivery_id`, `hash_scope=extracted_file_bytes` و`files[]`. لكل ملف `path`, `bytes`, `sha256`, و`record_count`، ويعيد الفاحص عدّ سجلات CSV/JSON حيث يمكن تحديدها آلياً (عدد سجلات الملف؛ للصور المفردة = 1). بصمة الأرشيف المضغوط، إن وجدت، تسجل منفصلة في `archive` ولا تحل محل بصمات الملفات المفكوكة.
2. `delivery_signature`: توقيع Ed25519 منفصل على البايتات الأصلية للـmanifest. يحتفظ المفتاح الخاص خارج المستودع؛ المفتاح العام الموثوق ثابت في المسار config/training-gate/trusted-ed25519-public.pem داخل المستودع؛ لا يقبله الحارس من سطر الأوامر ولا من profile أو حزمة البيانات. لا نعتبر commit Git توقيع تسليم بيانات.
3. `dataset_profile`: ملف JSON بملف تعريف بيانات مستند إلى SPDX Dataset Profile-aligned record، يتضمن المصدر والإصدار والرخصة والاستخدام البحثي والتجاري وتوزيع الأوزان وإعادة التوزيع والإسناد وطريقة الجمع/المعالجة ومراجعة بشرية. يجب أن تكون `license_status=verified` و`research_training_use=allowed` مع تسجيل `commercial_use` و`redistribution` و`model_weight_distribution` صراحةً وأن يوقّع المراجع ملف التعريف بتوقيع منفصل. هذا سجل Dr.Plant متوافق حقلياً مع مبادئ SPDX Dataset Profile، وليس ادعاءً بأن الملف اجتاز مدقق المطابقة الرسمي لـSPDX.
4. `split_manifest`: CSV يحتوي `image_path, group_id, split, sha256, phash, near_duplicate_group_id`. يجب أن تمثل `group_id` أقوى حد استقلال بيولوجي مناسب: vineyard/block للعنب، tree للحمضيات، source/site/acquisition للبندورة. لا تقبل pHash cluster بديلاً عن هوية المجموعة البيولوجية.
5. `taxonomy_map`: JSON يربط كل فئة مستخدمة في التدريب إما بكود EPPO صالح ومراجع، أو يصرّح باستبعادها مع سبب. لا نفرض EPPO على الأعراض العامة أو الحالة السليمة أو الصنف أو الفينولوجيا أو نقص العناصر؛ يجب تصنيف هذه الفئات صراحةً كغير مرضية وعدم خلطها بمعرفات الأمراض.
6. `gold_mask_audit`: مطلوب فقط لمهام segmentation أو المهام التي تعتمد فعلياً على أقنعة مشتقة. يجب أن يصف نوع القناع (`leaf_mask` منفصل عن `lesion_mask`)، ومراجعتين مستقلتين لكل الصور المعتمدة، وحداً أدنى لعدد الصور يحدده profile/المهمة، ومقاييس `mean_pairwise_iou` و`mean_pairwise_dice` و`boundary_f1` مع عتبات خاصة بالمهمة داخل تقرير المراجعة، والخلافات وحسمها. لا توجد عتبة IoU أو عدد صور عالمي مفروض هنا. مهمة segmentation تتطلب `lesion_mask`، ومهمة `mask_derived_shape` تتطلب `leaf_mask`؛ استخدم profile منفصلاً لكل نوع. يجب أن تكون قيم المقاييس الثلاثة وكل عتبة (عدد مفرد أو `min`/`max`) أعداداً صريحة منتهية (`finite`) داخل المجال `[0,1]`؛ تُرفض `NaN` و`±Infinity` والقيم خارج المجال والـbooleans والنصوص. كائن العتبة يقبل فقط المفتاحين `min` و`max`، ويجب أن يحتوي أحدهما على الأقل ويرفض المفاتيح الأخرى، وإذا وُجد `min` و`max` معاً فيجب `min <= max`. حقول العدّ (`independent_reviewers`, `reviewed_images`, `double_reviewed_images`, `minimum_images`) أعداد صحيحة صارمة وليست booleans أو كسوراً أو نصوصاً، و`conflict_resolution.unresolved_cases` عدد صحيح غير سالب ويساوي 0.

## سياسة الاستقلال وكشف النسخ

- يجب ألا يظهر `group_id` في أكثر من split.
- يجب ألا يظهر SHA-256 واحد في أكثر من split.
- يجب أن تكون حقول العدّ في تقرير near-duplicate أعداداً صحيحة صارمة وليست booleans أو كسوراً أو نصوصاً: `near_duplicate_pairs` و`reviewed_pairs` غير سالبين، و`cross_split_pairs` و`unresolved_pairs` يساويان 0. كما يجب أن تكون `threshold_hamming` عدداً صحيحاً صارماً ضمن المجال `0..63` المناسب لهاش 63-بت المستخدم في الفحص.
- يجب أن تكون مراجعة near-duplicate موثقة بتقرير مستقل يتضمن الخوارزمية والإصدار والعتبة وعدد الأزواج العابرة للتقسيمات؛ وجود زوج غير محسوم أو عابر للتقسيمات يفشل البوابة.
- إذا كان `near_duplicate_pairs > 0` فيجب أن يساوي `reviewed_pairs` قيمة `near_duplicate_pairs`، وأن يوجد ملف حسم بشري مشار إليه بـ`review_resolution_ref` وأن يوجد `review_resolution_signature`. يُوقّع ملف الحسم منفصلاً بالمفتاح الخاص، ويجب أن يظهر صراحةً كعنصر مستقل بدور `near_duplicate_review_resolution` في `signatures_required_from_owner` أثناء الفحص البنيوي قبل التوقيع، مع مسار توقيعه؛ لا يشترط وجود ملف التوقيع نفسه قبل عملية التوقيع، لكن يجب أن يوجد ملف الحسم المشار إليه.
- pHash وembeddings أدوات كشف مساعدة وليست برهاناً مطلقاً على غياب كل التحويرات. يجب مراجعة الأزواج المشتبه بها وتوثيق القرار.
- لا تُفرض نسب 70/15/15 إذا كان عدد المجموعات لا يسمح. استقلال الاختبار أهم من النسبة الشكلية.

## تشغيل محلي / CI

```bash
python scripts/research/validate-training-gate.py \
  --profile research/training-gates/profiles/<dataset>.json \
  --profile-signature research/training-gates/profiles/<dataset>.json.sig \
  --data-root /path/to/dataset \
  --trusted-public-key config/training-gate/trusted-ed25519-public.pem \
  --expected-task classification \
  --report artifacts/training-gate-report.json
```

يجب توقيع profile نفسه، وmanifest، وملف SPDX، وsplit manifest، وتقرير near-duplicate، وخريطة التصنيفات بالمفتاح الموثوق نفسه؛ كما يوقّع تقرير Gold Masks عند اشتراطه، ويوقّع ملف الحسم البشري المنفصل عند `near_duplicate_pairs > 0`. يجب تشغيل هذا الفحص قبل أي استيراد/تدريب. فشل أي شرط يعيد exit code غير صفري. ملفات الصور الكبيرة لا يلزم وضعها في Git؛ يمكن للـrunner جلبها من مخزن معتمد، ثم تمرير جذرها إلى الفاحص.

## حدود v1

- الفاحص يتحقق من البايتات والحقول والتوقيعات والتقسيمات والوثائق التي يزوده بها profile؛ لا يستطيع إثبات صدق هوية الشجرة/الكرمة أو صحة المراجع البشرية من تلقاء نفسه.
- التوقيع يثبت أن حامل المفتاح وقّع الملف، ولا يثبت وحده صحة مضمون الترخيص. يجب أن تكون مراجعة المصدر والرخصة بشرية وموثقة. وإذا وُجدت أزواج pHash، فيلزم ملف حسم بشري موجود وموقّع منفصلاً بتوقيعه الخاص، ويُدرج في قائمة الملفات المطلوب توقيعها من المالك ضمن الفحص البنيوي قبل التوقيع.
- `RESEARCH-GO` لا يفتح تدريب segmentation إن لم تتوفر Gold Masks مناسبة، ولا يجيز نشر نموذج إنتاجي.
- Ablation بوابة لاحقة مستقلة: Shape only, Color only, Texture only, التركيبات الثنائية، Full hybrid؛ مع effect size وتباين البذور واختبار paired مناسب (مثل McNemar عند ملاءمته). لا تستخدم مجموعة الاختبار لاختيار الفروع أو ضبطها.

## استخدام البوابة من أي workflow تدريبي

أضف خطوة `uses: ./.github/actions/verify-training-gate` بعد checkout وتجهيز البيانات وقبل أمر التدريب، مع `profile` و`data-root`. يوجد workflow يدوي `Dr.Plant training readiness` لتشغيل الفحص ورفع التقرير. لا يبدأ أي سكربت تدريب محمي إذا غابت وسائط البوابة أو أعادت `NO-GO`.

## تمرير البوابة إلى سكربت تدريب

أضف الوسائط الثلاث التالية إلى أي أمر تدريب محمي:

```bash
--training-profile path/to/profile.json \
--training-profile-signature path/to/profile.json.sig \
--training-data-root /path/to/extracted/dataset
```

المفتاح العام الموثوق له مسار ثابت داخل المستودع: config/training-gate/trusted-ed25519-public.pem. لا يستطيع مشغّل التدريب اختيار مفتاح بديل. المفتاح الخاص يبقى خارج المستودع ولا يُرفع إلى GitHub. إذا غاب الملف العام الثابت، يفشل الحارس NO-GO.

## Google Colab notebooks

دفاتر Colab الستة القديمة محجوبة مؤقتاً fail-closed. لا تستخدمها حتى إنشاء تدفق جديد يقرأ profile والتوقيع من إعداد موثوق، ويستخدم المفتاح العام الثابت في المستودع، ويفحص حقوق الأرشيف قبل التنزيل ثم يعيد فحص الملفات بعد الاستخراج وقبل التدريب.


## تقوية إثبات هوية المجموعة البيولوجية

لم يعد وجود `group_id` غير فارغ كافياً. يجب أن يحتوي split manifest على:
`group_identity_source`, `group_identity_evidence_ref`,
`group_identity_evidence_sha256`, `group_identity_verified_by`,
`group_identity_status`.

يشير `group_identity_evidence_ref` إلى ملف JSON داخل جذر البيانات، ويجب أن تطابق بصمته SHA-256 القيمة المسجلة. يضم سجل الإثبات `group_id` و`grouping_unit` ومصدر الهوية ومرجع السجل الأصلي وبصمته ومراجع التحقق وتاريخه وحالة `verified`. يتحقق الفاحص من وجود السجل وبصماته وتطابقه مع صف الصورة ووحدة التجميع المحددة في profile. كما يرفض استعمال pHash أو SHA-256 أو معرف مجموعة النسخ القريبة كبديل عن الهوية البيولوجية.

يجب إدراج ملفات سجل الهوية والسجلات الأصلية المشار إليها ضمن delivery manifest وتوقيعها. هذا يرفع قابلية التدقيق ولا يثبت صدق المضمون وحده؛ تبقى مراجعة مصدر السجل وهوية الكرمة/الشجرة/الموقع مسؤولية بشرية موثقة.

## ربط ملف الاعتماد بنوع التدريب الفعلي

لا يكفي أن يعلن profile عن `task_scope`. يمرر كل مدخل تدريب قيمة `--expected-task` يحددها سجل مركزي داخل `scripts/training_gate_guard.py` ولا يستطيع مشغّل الأمر استبدالها. يجب أن يحتوي `task_scope` الموقّع على هذه المهمة بالضبط، وإلا تعيد البوابة `NO-GO`. المهام المقبولة حصراً: `classification`, `self_supervised`, `segmentation`, `mask_derived_shape`. تدريب `train_grape_morphology_fusion.py` مربوط بـ`mask_derived_shape` ولذلك يتطلب مراجعة Gold Leaf Masks؛ لا يمكن تمرير ملف تصنيف عادي له. كما أن workflow اليدوي يطلب نوع المهمة صراحةً، لكنه لا يتجاوز الربط الثابت داخل مدخل التدريب نفسه.


## ربط التنفيذ الفعلي ببيانات Phase 0

بعد نجاح الفاحص، يتحقق `training_gate_guard.py` أيضاً من أن `data_root` الفعلي الذي سيقرأه المدرّب يطابق جذر البيانات الذي فُحص، وأن ملف manifest الذي سيقرأه المدرّب هو الملف نفسه المحدد في profile الموقّع. أي اختلاف يعيد `NO-GO` قبل تحميل البيانات أو بدء التدريب. لذلك يجب أن يكون ملف split الموقّع هو نفسه manifest الذي يمرره المدرّب، ويمكن أن يحتوي أعمدة إضافية يحتاجها نموذج بعينه.

تم حجب ثلاثة مدخلات قديمة مؤقتاً لأنها تنشئ تقسيماتها داخلياً ولا تستهلك split الموقّع: `train_citrus_field_v3.py`, `train_lemon_v3_exploratory.py`, و`train_vitis_morphology.py`. يمكن إعادة فتحها بعد تعديلها لاستخدام manifest الموقّع نفسه. أما بقية المداخل المسجلة فتُلزم بتمرير جذر الصور وملف التقسيم الفعلي إلى guard.


كما يفحص split manifest اتساق الأعمدة التي تقرؤها سكربتات التدريب: إذا وُجد `relative_path` أو `processed_path` فيجب أن يطابق `image_path` حرفياً بعد تطبيع المسار؛ وإذا وُجد `class_label` فيجب أن يطابق `source_class`؛ وإذا وُجد `group_id_for_split` فيجب أن يطابق `group_id`. لا يُقبل split باسم `val` لأن مداخل التدريب المعتمدة تستخدم `validation`. بهذه الطريقة لا يستطيع صف التدريب الإشارة إلى صورة أو تسمية أو مجموعة مختلفة عن التي دققتها البوابة.


## إضافة متطلبات الأدلة على مستوى الصورة (29-11-2026)

كل صف split يجب أن يتضمن label_evidence_status وlabel_evidence_ref وlabel_evidence_sha256 وlabel_reviewer_id وlabel_review_date. ملف JSON المشار إليه يثبت الفئة وحالة الدليل والمراجع وطريقة المراجعة ومصدر الدليل وبصمته. مهام التشخيص الخاضعة للإشراف لا تقبل إلا expert_confirmed؛ self_supervised يسمح بالحالات الأربع لأن الوسوم لا تدخل هدف التعلم ولا يجيز استعمالها كحقيقة تشخيصية.

يعيد المدقق حساب SHA-256 وpHash من bytes الصورة نفسها، ولا يثق بقيمة pHash الموجودة في CSV حتى لو كان CSV موقعاً. أي اختلاف يوقف البوابة. دفاتر Colab القديمة محجوبة مؤقتاً fail-closed حتى تحويلها إلى تشغيل البوابة قبل التنزيل/الاستخراج والتدريب؛ لا تستخدم الخلايا القديمة لتجاوز الحظر.


## جذر الثقة الثابت (29-11-2026)

لا يقبل training guard مفتاحاً عاماً يختاره مشغّل الأمر. يقرأ المفتاح حصراً من config/training-gate/trusted-ed25519-public.pem. يبقى هذا الملف غير موجود حالياً عمداً، ولذلك كل تشغيل تدريب سيبقى NO-GO حتى يعتمد مالك المشروع مفتاحاً عاماً مناسباً ويضيفه عبر تغيير مراجَع. لا تضع المفتاح الخاص في المستودع أو في Colab.


## تغطية الفئات في التقسيمات (20 كانون الأول 2026)

أصبح الفاحص يرفض أي split manifest لا يحتوي التقسيمات الثلاثة `train` و`validation` و`test`، أو لا تظهر فيه كل فئة `source_class` في التقسيمات الثلاثة معاً. بما أن البوابة تمنع أصلاً انتقال `group_id` بين تقسيمين، فإن ظهور كل فئة في التقسيمات الثلاثة يضمن وجود ثلاث مجموعات مستقلة على الأقل لتلك الفئة. الخطأ يعيد `required_split_missing` أو `class_missing_from_split` مع اسم الفئة والتقسيم الناقص. هذا يطابق شرط `prepare_training_splits.py` و`prepare_classification_splits.py` ويمنع توقيع manifest ينتج تقييماً ناقص الفئات أو اختباراً بلا تمثيل لفئة.


## فحص الجاهزية البنيوية قبل التوقيع (20 كانون الأول 2026)

الأداة `scripts/research/audit_phase0_readiness.py` تفحص حزمة أدلة Phase 0 **قبل التوقيع** بنفس دوال الفاحص fail-closed، دون التحقق من توقيعات Ed25519. الغرض منها مساعدة المالك/فريق البيانات على اكتشاف النواقص البنيوية قبل عملية توقيع offline، وليست بوابة سماح ولا تستطيع السماح بأي تدريب:

```bash
python scripts/research/audit_phase0_readiness.py \
  --profile research/training-gates/profiles/<dataset>.json \
  --data-root /path/to/dataset \
  --expected-task classification \
  --report artifacts/phase0-readiness.json
```

- تعيد الحالة `PASS_STRUCTURE_ONLY` (رمز خروج 0) فقط عندما تنجح كل الفحوص البنيوية غير الموقعة. أي نقص يعيد `BLOCKED` (رمز خروج 2) مع قائمة `blockers` كاملة بدلاً من إيقاف الفاحص عند أول خطأ.
- تعيد دائماً `research_training_allowed=false` و`training_authorization=NONE` و`signature_verification_performed=false`، ولا يستدعيها أي مدخل تدريب ولا يستخدمها `training_gate_guard.py`.
- تدرج في `signatures_required_from_owner` كل ملف يجب أن يوقّعه المالك، وفي `owner_controlled_followups` ما يبقى مسؤولية المالك مثل غياب جذر الثقة. عند `near_duplicate_pairs > 0` يظهر ملف الحسم البشري صراحةً كعنصر مستقل بدور `near_duplicate_review_resolution` مع مسار توقيعه المنفصل، ويجب توقيعه offline بالمفتاح الخاص؛ وجود ملف الحسم مطلوب، أما ملف التوقيع فلا يُشترط وجوده قبل التوقيع.
- الفحص البنيوي الناجح **لا يعني** أن الحزمة موقعة أو أن التدريب مسموح؛ يجب بعدها تشغيل `validate-training-gate.py` بالتوقيعات والمفتاح العام المعتمد.

## ما يبقى على المالك لحله دون وضع المفتاح الخاص في المستودع

الحالة في المستودع حتى 20 كانون الأول 2026 ما زالت NO-GO:

1. `config/training-gate/trusted-ed25519-public.pem` غير موجود عمداً؛ لا يوجد مفتاح عام معتمد ولا مفتاح خاص في المستودع.
2. لا يوجد حتى الآن profile موقّع ولا حزمة أدلة موقعة لأي مجموعة بيانات.
3. لا توجد مجموعة بيانات موثقة الصلاحية لهذا التدريب: السجلات الحالية تشير إلى تعارض تسمية وتكرارات في أرشيف العنب البرتغالي (`research/portugal-grapevine-archive-audit-2026-11-30.md`)، وغياب ربط كل صورة بمصدرها/كرمتها/موقعها في المرشحين الآخرين كما هو موثق في `docs/TRAINING_GATE_REVIEW_AR-2026-11-29.md` و`research/training-results/NEXT_UNUSED_IMAGE_TRAINING_PLAN.md`. لا يجوز اختراع `group_id` أو مراجع أو توقيعات.

خطوات المالك الآمنة:

1. إنشاء زوج مفاتيح Ed25519 على جهاز/بيئة مملوكة للمالك خارج GitHub، والاحتفاظ بالمفتاح الخاص بعيداً عن المستودع وColab والـDrive المشترك والسجلات. لا يُضاف المفتاح الخاص إلى أي ملف في المستودع.
2. إضافة المفتاح العام فقط إلى `config/training-gate/trusted-ed25519-public.pem` عبر تغيير مراجَع. هذه الإضافة لا تكفي وحدها للسماح بالتدريب.
3. تجهيز جذر البيانات والأدلة المطلوبة (delivery manifest، dataset profile، split manifest، تقرير near-duplicate، taxonomy map، وسجلات إثبات الهوية وحالة الدليل لكل صورة) وتشغيل أداة الفحص البنيوي أعلاه حتى تعيد `PASS_STRUCTURE_ONLY`.
4. توقيع ملف الـprofile وكل ملف يظهر في `signatures_required_from_owner` محلياً بالمفتاح الخاص، بما في ذلك ملف الحسم البشري `near_duplicate_review_resolution` عند وجود أزواج near-duplicate موجبة، ووضع ملفات `.sig` في المسارات التي يشير إليها الـprofile أو تقرير near-duplicate. مثال التوقيع المحلي دون وضع المفتاح في المستودع:
   ```bash
   openssl pkeyutl -sign -inkey /owner-offline/private.pem -rawin -in <artifact> -out <artifact>.sig
   ```
5. تشغيل البوابة الموقعة:
   ```bash
   python scripts/research/validate-training-gate.py \
     --profile <profile.json> --profile-signature <profile.json.sig> \
     --data-root /path/to/dataset \
     --trusted-public-key config/training-gate/trusted-ed25519-public.pem \
     --expected-task classification
   ```
   `RESEARCH-GO` يسمح فقط بتجربة بحثية ضمن نطاق المهمة الموقعة، ولا يفعّل نموذجاً في التطبيق ولا يجيز الاعتماد الهجين أو التشخيص الحقلي.

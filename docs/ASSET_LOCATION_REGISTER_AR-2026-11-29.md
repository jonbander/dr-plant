# فهرس الأصول ومطابقة GitHub / Google Drive — Dr.Plant

**تاريخ اللقطة:** 2026-11-29  
**المستودع المرجعي:** `jonbander/dr-plant`  
**نقطة أساس المقارنة:** `dea9317f70e1290fd69d55e8d294e6b0bd4cbb33`  
**الحالة:** سجل تأسيسي غير مكتمل؛ لا يدعي إجراء جرد حي شامل لـDrive.

## 1. قاعدة القراءة

هذا الفهرس هو نقطة الدخول الوحيدة لمعرفة مكان الأصول وحالتها. يجب تحديثه على GitHub عند أي إضافة أو نقل أو تحقق أو حذف. التفاصيل الفنية تبقى في Model Cards وتقارير التدقيق المتخصصة، ويشير هذا الفهرس إليها بدلاً من تكرارها.

قيم التحقق:
- `verified_sha256`: تطابقت بصمة SHA-256 للنسخة البعيدة أو المسترجعة.
- `verified_size_only`: تطابق الاسم والحجم فقط؛ لا يثبت تطابق المحتوى.
- `listed_only`: ظهر الاسم في قائمة الملفات دون تحقق من المحتوى.
- `not_checked`: لم يتم التحقق من النسخة البعيدة في هذه المراجعة.

قيم الحالة:
- `canonical_github`: الملف المرجعي في GitHub.
- `backup_drive`: نسخة احتياطية على Drive.
- `source_archive_drive`: أرشيف مصدر خام على Drive.
- `github_only`: لم تسجل نسخة Drive موثقة.
- `conflict`: اختلاف أو تعارض يحتاج حسم.
- `unknown`: الموقع/الحالة غير محسومين.

## 2. ما تحقق في GitHub

توجد على نقطة الأساس وثائق وملفات بحثية تشمل:
- سجل النماذج والأدلة: `docs/RESEARCH_MODEL_REGISTRY_AR.md`.
- سجل Drive التاريخي: `docs/DRIVE_BACKUP_REGISTER.md`.
- خط التدريب وتقسيم البيانات: `docs/TRAINING_PIPELINE.md`.
- موجّه النماذج: `src/services/modelRouter.ts`.
- بيان نموذج الإنتاج المعطل افتراضياً: `public/models/plant-disease/manifest.json`.
- عقود Lemon V3 وCitrus Field V3 ضمن مجلدات النتائج.
- نتائج وتجارب العنب المرضية والمورفولوجية ضمن `results/`, `research/`, و`data/vitis-morphology/`.

وجود Model Card أو metrics لا يثبت وحده أن جميع الأوزان أو ملفات ONNX الخارجية موجودة أو سليمة؛ يجب التحقق من كل ملف فعلياً.

## 3. عناصر Drive التي سجلها الفهرس التاريخي

يسجل `docs/DRIVE_BACKUP_REGISTER.md` ظهور عناصر عديدة على Drive في مراجعات 2026-11-24 وما بعدها، ومنها:
- أرشيفات ESCA وGVLiD وNGLD وLemon وPlasmopara وMulti-crop.
- حزم نتائج التدريب والتدقيق.
- `SHA256SUMS.txt` وإصداراته.
- حزم مورفولوجيا العنب الفرنسي.
- ملفات تدريب وتقارير متفرقة.

هذه معلومات تاريخية من السجل الموجود في GitHub وليست تأكيداً بأن العناصر لا تزال موجودة الآن. لا توجد في هذه المراجعة جلسة Drive حية لإعادة التحقق من القائمة أو البصمات البعيدة.

## 4. سجل المطابقة الأولي

| الأصل/المجموعة | مرجع GitHub | سجل Drive التاريخي | تحقق Drive في 2026-11-29 | القرار |
|---|---|---|---|---|
| Citrus Field V3 | `results/citrus-field-v3/` | غير محسوم في هذه اللقطة | `not_checked` | احتفظ بالمرشح البحثي؛ طابق الأوزان والعقد والوسوم لاحقاً |
| Lemon V3 | `results/lemon-v3/` | حزمة تدريب مذكورة في سجل Drive | `not_checked` | طابق ONNX والملف الخارجي `.onnx.data` والوسوم والبصمات |
| Grape disease Mendeley | `results/` و`research/` ذات الصلة | حزم بحث/تدريب مذكورة تاريخياً | `not_checked` | افصل أصول المرض عن المورفولوجيا |
| Grape morphology / Dryad | `data/vitis-morphology/` و`results/` | حزمة مورفولوجيا فرنسية مذكورة تاريخياً | `not_checked` | احتفظ بمهمة الصنف/الشكل منفصلة |
| Grape Leaf Health Mendeley V1 teacher + continual candidate | `results/grape-morphology-fusion-2026-11-26/` (teacher `.pt`, candidate `.pt`, candidate ONNX + manifest + validation report) | غير محسوم في هذه اللقطة | `not_checked` | أوزان بحثية؛ ONNX parity على validation ناجح، لكن لا اختبار مستقل للمرشح ولا Android/Syria validation |
| Walnut | لا يوجد نموذج مخصص مثبت في نقطة الأساس | لا يوجد عنصر محدد مثبت في السجل المتاح | `not_checked` | `NO MODEL / DATA REQUIRED`؛ لا تفترض خلو Drive قبل فحصه |
| Plasmopara V2 | تقارير/نتائج بحثية مرتبطة | أرشيف Plasmopara مسجل تاريخياً | `not_checked` | لا تُفعّل؛ طابق حزمة المصدر والنتائج وسجل التدريب |
| ESCA Mendeley V1 | تقارير تدقيق ضمن `data/` و`docs/` | أرشيف المصدر مسجل تاريخياً | `not_checked` | احتفظ بقرار إيقاف التدريب بسبب تسرب الكاميرا/الفئة |

**تنبيه:** لم يتم إجراء مقارنة SHA-256 بين GitHub وDrive في هذه المراجعة. لا تعتبر أي صف أعلاه إثبات تطابق أو فقدان.

## 5. ما يلزم لإكمال المطابقة

لكل عنصر:
1. اعثر على الملف في Drive بالاسم والمسار، وسجل معرّف الملف إن توفر.
2. قارن الحجم بالبايت وعدد الملفات/محتويات الأرشيف.
3. احسب SHA-256 للأرشيف أو استرجع الملف إلى بيئة موثوقة واحسبه.
4. إذا كان الأرشيف يحتوي صوراً، افحص manifest وبصمات الملفات الداخلية والتكرارات.
5. قارن النسخة مع سجل GitHub والـcommit الذي أشار إليها.
6. صنفها: `verified_sha256`, `verified_size_only`, `listed_only`, `not_checked`, أو `conflict`.
7. سجل قرار الاحتفاظ/النقل/الحذف. لا حذف قبل إثبات النسخة النهائية.

## 6. أعمدة سجل الأصول المستقبلي

استخدم هذا القالب لكل أصل جديد:

| asset_id | filename | crop/task | source_url | license | drive_path | github_reference | bytes | file_count | sha256 | remote_verification | status | last_checked | notes |
|---|---|---|---|---|---|---|---:|---:|---|---|---|---|---|
| `TBD` | — | — | — | — | — | — | — | — | — | `not_checked` | `unknown` | — | لا تُملأ قيمة قبل التحقق |

## 7. قائمة منع الازدواج

- لا تنشئ وثيقة ثانية لتقرير موجود؛ حدّث الوثيقة المرجعية أو أضف تقريراً بإصدار جديد مع رابط واضح للسابق.
- لا ترفع نسخاً متطابقة من الأرشيفات بأسماء مختلفة دون سبب موثق.
- لا تستخدم أسماء مثل `final-final-v2`; استخدم معرف تشغيل/إصدار وتاريخاً.
- لا تُبقِ manifests متضاربة في فروع متعددة دون تحديد الفرع المرجعي.
- كل نقل أو استبدال يجب أن ينتج commit يحدث هذا السجل في العملية نفسها.

## 8. سجل تغييرات الفهرس

| التاريخ | التغيير | الالتزام |
|---|---|---|
| 2026-11-29 | إنشاء فهرس الأصول ومركز التحكم وسياسة مصدر الحقيقة على فرع مراجعة مستقل؛ لا مزامنة حية مع Drive | `research/source-of-truth-2026-11-29`؛ commit مركز التحكم `1ead11e40dc2abe0f2579d96b6db0a956e8a6591` |



## تحديث 29-11-2026 — العنب الخماسي

أُدرج المعلم الخماسي ومرشح fine-tuning في سجل النماذج المركزي. ملفات GitHub المرجعية: `results/grape-morphology-fusion-2026-11-26/grape-leaf-health-teacher-best.pt`, `grape-leaf-continual-finetune-candidate.pt`, و`grape-leaf-continual-finetune-candidate-160.onnx` مع `manifest.json` و`onnx-validation-report.json`. لا يوجد تحقق حي لنسخ Drive أو بصماتها في هذه اللقطة؛ تبقى حالة Drive `not_checked`.


## Citrus Field V3 pHash audit artifacts

- `research/manifests/staging/citrus-field-v3-phash.csv` — 610 صفوف تتضمن SHA-256 وpHash وgroup/split metadata.
- `research/manifests/reports/citrus-field-v3-phash-audit.json` و`citrus-field-v3-phash-near-duplicates.csv` — FAIL: خمسة أزواج، واحد cross-split وواحد cross-label.
- `research/manifests/reports/citrus-field-v3-recommended-partition-tree-audit.json` — FAIL: 13 group-leakage conflicts.
- `scripts/research/audit-phash.py` و`test_audit_phash.py` — أداة التدقيق واختباراتها. لا توجد صور أصلية في هذه الحزمة؛ هذه manifests وبصمات فقط.


## Vitis Morphology V2 experiment artifacts

- `results/vitis-morphology-v2-2026-11-27/`: metrics JSON, per-fold predictions, 100-row shape feature table, extraction audit, leaf-crop embeddings NPZ/JSON, contact sheet, README.
- `results/vitis-morphology-gold-masks-2026-11-27/`: README, gold-mask review template and sample manifest. No human-reviewed gold masks; review.html could not be transferred (connector returned empty content), so no empty file was kept.
- Source license: `research/licenses/vitis_morphology/LICENSE-CC0-1.0.txt`. Raw 2.32 GB archive is not in GitHub; Drive status not reverified.
- Algeria source records/checksums: `research/licenses/algeria_grape_morphology_v1/`; image archive is 1.6 GB and not in GitHub. License metadata CC BY 4.0 declared; sample images are graph-paper controlled, not field. No disease labels.


## Legacy DrPlant model-test HTML — Library only

- Artifact name: `DrPlant-trained-model-test.html`; 13,231 bytes; created 2026-11-26. It is present in ChatGPT Library, not in the GitHub tree and not verified in Drive.
- The page pins raw model downloads to commit `79839b87b06539d3c9d819ccf26a54a3ef9d9894` and exposes PlantVillage 38-class, Lemon 18-class, and Citrus Field V3 4-class routes.
- It is a local-browser research harness, not the canonical app or a production route. It displays top-5 Softmax scores and explicitly lacks reliable out-of-distribution rejection/calibration. The Citrus Field V3 metric shown there (86.57%) is now marked split-integrity FAIL in main; do not use it as acceptance evidence.
- Decision: leave this legacy HTML in Library for now; do not copy it into main unchanged because its pinned commit and model claims are stale. A revised research harness would need current asset pins and explicit abstention behavior.

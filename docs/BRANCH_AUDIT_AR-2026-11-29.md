# تدقيق فروع Dr.Plant وطلبات السحب — 29 تشرين الثاني 2026

**المستودع:** jonbander/dr-plant  
**main عند التدقيق:** 670a2ae039dedbb536cefb99906e3444375db510  
**نطاق الفحص:** 59 فرعاً، مع مقارنة كل فرع مع main وقراءة طلبات السحب المفتوحة.

## النتيجة التنفيذية

- عدد الفروع عند بداية التدقيق: **59** شاملاً main. بعد إنشاء فرع المصالحة `integration/reconciled-evidence-2026-11-29` أصبح العدد الحالي **60** شاملاً main.
- **55 فرعاً متباعداً** عند بداية التدقيق؛ أصبح العدد **56** بعد إضافة فرع المصالحة PR #53.
- **فرعان متأخران** دون أي التزام متقدم أو ملف مختلف في مقارنة commit:
  - `integration/phase1-close-2026-11-27`: 15 التزاماً خلف main.
  - `training/multisymptom-multidisease-v1`: 19 التزاماً خلف main.
- `gh-pages` لا يملك سلفاً مشتركاً مع main؛ يعامل كخط نشر مستقل ولا يحذف. فحص شجرته كشف 30 مساراً خاصاً به (PWA bundle وملفات ONNX/labels/manifest)، وملف index.html واحداً مختلفاً عن main.
- **تعارض نشر مهم:** commit `a26b494` بتاريخ 2026-11-24 يحتوي `models/plant-disease/manifest.json` على `enabled:true` و3 مسارات مفعّلة (العنب/الحمضيات/البندورة)، وكلها `reviewStatus=candidate` و`pilotMode=true` و`thresholdsReviewed=true`. كود JS المنشور يسمح بنتيجة `possible_match` برسالة «اشتباه بصري تجريبي فقط» عند هذه الحالة؛ إذن هذا تشغيل تجريبي فعلي وليس bundle معطلاً.
- ملف README في gh-pages يصرّح أن النموذج تجريبي، درجاته raw وغير معايرة، ولا يوجد تحقق ساحلي سوري. لكن اسم مسار العنب `french_grape_leaf` يستخدم PlantVillage متعدد المحاصيل وليس بيانات صنف فرنسي محلي، ومسار `citrus_syrian` يعتمد بيانات بستان مغربي؛ الأسماء لا تعني تحققاً محلياً.
- `main` الحالي مختلف: `public/models/plant-disease/manifest.json` يحتوي `enabled:false` وrouter الحالي يضع label mapping على `missing`. لم أؤكد أن نسخة Pages متاحة للعامة حالياً لأن endpoint العام لم يكن قابلاً للتحقق، لذلك أثبت هنا حالة فرع النشر لا حالة استجابة الموقع الحية.
- لا تُعطّل أو تحذف gh-pages بصمت؛ يلزم قرار صريح بشأن إبقاء pilot التجريبي أو تعطيله.
- لا توجد عملية حذف فرع/ref متاحة في اتصال GitHub الحالي. لم يتم حذف أي فرع، ولم يُستخدم update_ref للتحايل على الحذف.

## طلبات السحب المفتوحة

### PR #48 — Morphology V1/V2 والبوابات

- الفرع: `research/morphology-v1-repair-2026-11-27`
- الرأس: `9090cc381bb28e4eb9e1ed861d85fbaa8ee2615b`
- مقارنة commits: 93 ahead / 33 behind؛ 156 ملفاً متغيراً في PR.
- مقارنة شجرة الملفات الحالية: 118 مساراً موجوداً في الفرع وغير موجود في main، و30 مساراً موجوداً في الاثنين لكن بمحتوى مختلف، و144 مساراً في main وغير موجود في الفرع.
- من الأصول الثنائية الخاصة بالفرع: `results/vitis-morphology-v2-2026-11-27/leaf-crop-embeddings.npz` و`mask-preview-contact-sheet.jpg`. بقية ملفات الأوزان المعروفة في مجلد grape morphology لها Git blob SHA مطابق لما في main.
- لا توجد check-runs مسجلة لرأس PR، وحالة status بلا نتائج، وGitHub لا يعتبره جاهزاً للدمج.
- يتضمن عملاً بحثياً مفيداً: بوابة تدريب موقعة fail-closed، تدقيق هوية الكرمة، وأبحاث فصل الورقة. لكنه فرع قديم يفتقد ملفات أحدث في main؛ لا يدمج كاملاً قبل إعادة تأسيسه ومراجعة 30 ملفاً متغيراً وفحص البوابة والاختبارات.

### PR #50 — Mediterranean evidence refresh

- الفرع: `integration/reference-refresh-2026-11-27`
- الرأس: `8a09d39164da508892bb75b067cfae7f3b2c90a2`
- مقارنة commits: 8 ahead / 31 behind؛ ستة ملفات متغيرة.
- سجل النماذج في الفرع يحتوي 9 سجلات فقط، مقابل 14 في main؛ الدمج المباشر يسقط خمسة سجلات موجودة.
- سجل المعرفة في الفرع لا يحتوي سجل Citrus Zenodo V1 الموجود في main، ويضيف سجلاً آخر لـPlasmopara من DOI نفسه الموجود أصلاً في سجل main.
- توجد مخالفة ترخيصية: فرع PR يكتب CC BY 4.0 لمجموعة Plasmopara بينما وصف PR نفسه يصرّح بأن حقل حقوق Zenodo غير محسوم. لذلك لم تُعتمد هذه القيمة.
- تحديثات آمنة تم انتقاؤها إلى فرع مصالحة جديد: تدقيق GVLiD، تأكيد مستوى سجل ترخيص FieldVitis مع إبقاء حظر التدريب بسبب المصدر/EXIF، تفاصيل Portugal، سجل Fez citrus كـmetadata-only، سجل الصور المستخدمة وغير المستخدمة، ونتائج open-set والمعايرة. حُفظت سجلات main ولم يُكرر DOI الخاص بـPlasmopara.

## مرشحو التنظيف — لا حذف منفذ

- الفرعان المتأخران المذكوران أعلاه مرشحان للفحص النهائي؛ المقارنة تثبت عدم وجود commits متقدمة، لكنها لا تمنحنا صلاحية حذف ref في الأداة الحالية.
- `gh-pages` ليس مرشح حذف؛ لا سلف مشتركاً ويحتوي 30 مسار نشر فريداً، بينها manifest يفعّل pilot بحثياً. يلزم قرار منفصل بشأن تشغيله.
- `research/source-of-truth-2026-11-29` و`research/three-crop-v1-scope-2026-11-29` يحتويان تاريخ commits فريداً رغم أن مخرجاتهما الأساسية أصبحت ممثلة في main؛ لا يحذفان قبل مراجعة الشجرة والروابط.
- كل فرع آخر متباعد يحتاج فحصاً بحسب الملفات والأصول وPRs؛ لا يصح تصنيف 55 فرعاً كنسخ مكررة.

## القرار

1. إبقاء main مرجعاً وحيداً.
2. عدم دمج PR #48 أو #50 بصورتهما الحالية.
3. انتقاء التحديثات الصحيحة فقط في فرع مصالحة يبدأ من main.
4. لا حذف للأفرع أو الأصول قبل إثبات عدم وجود نسخة فريدة وبصمة قابلة للاسترجاع.
5. إعادة فحص GitHub Actions ودمج فرع المصالحة فقط بعد نجاح التحقق.



## أصول تدقيق pHash التي أُنقذت من PR #48

نُقلت إلى فرع المصالحة ملفات التدقيق النصية/الجدولية القابلة لإعادة الاستخدام فقط، دون دمج PR #48 كاملاً:
- Citrus Field V3: report JSON، near-duplicate CSV، recommended partition tree audit، و610-row staging manifest مع SHA-256/pHash/group/split.
- GVLiD V5 curated subset: report JSON، near-duplicate CSV، و1,323-row staging manifest.
- أداة `scripts/research/audit-phash.py` واختباراتها `scripts/research/test_audit_phash.py`.
هذه الملفات تحفظ نتيجة FAIL للحمضيات وPASS للجزء المنقح من GVLiD، ولا تحتوي صوراً أصلية.


## مرشحو الحذف الأقوى بعد الدمج — لم يُحذف أي فرع

فحص شجرة الملفات مع مقارنة commit history أظهر المرشحين التاليين دون وجود ملفات فريدة عن main:

- `docs/master-inventory-2026-11-29`: شجرة الملفات مطابقة تماماً لشجرة main (385 ملفاً، صفر اختلافات/ملفات فريدة)، وPR #52 الذي أنشأه مدمج. مرشح حذف قوي بعد التأكد من عدم وجود استخدام خارجي.
- `integration/phase1-close-2026-11-27`: متأخر 15 التزاماً، صفر مسارات فريدة، و7 ملفات أقدم من main. لا يوجد PR مفتوح له.
- `training/multisymptom-multidisease-v1`: متأخر 19 التزاماً، صفر مسارات فريدة، و16 ملفاً أقدم من main. لا يوجد PR مفتوح له.
- `research/source-of-truth-2026-11-29`: صفر مسارات فريدة واختلاف ملف واحد؛ المحتوى الأساسي ممثل في main بعد PR #51.
- `research/three-crop-v1-scope-2026-11-29`: صفر مسارات فريدة وثلاثة ملفات مختلفة؛ البروتوكول موجود في main بعد PR #51.

هذه قائمة مرشحين وليست حذفاً منفذاً. لم تتوفر عملية delete branch/ref؛ لا نغيّر SHA أو نحرك ref للتحايل. تبقى فروع archive/* محفوظة، كما تبقى الفروع التي تحتوي ملفات فريدة (خصوصاً morphology وpilot وNGLD وPlasmopara وthree-crop scout) حتى مراجعتها أو دمجها.


## Current status after PR #53 merge and PR #50 closure

- Main commit: `e7a4adf9fe8906196da4206b1c0a63856c0f7fcb`.
- PR #53 merged; PR #50 closed as superseded; PR #48 remains open for unique morphology/gate work. New PR #54 branch `research/morphology-evidence-2026-11-29` is being prepared.
- Current branch refs: 61 including main (the count includes PR #54 branch). The prior 60-branch snapshot had 56 diverged, 2 behind, and gh-pages unrelated; PR #54 adds one ahead-only branch before merge.
- `integration/reconciled-evidence-2026-11-29` now has a tree identical to main (397 files; zero changed or unique paths) and is a strong deletion candidate after PR #53 merge.
- `integration/reference-refresh-2026-11-27` has zero unique paths after PR #53 and PR #50 closure; its safe updates are in main. It has 15 older/different files and is a deletion candidate after final diff review.
- `docs/master-inventory-2026-11-29`, `integration/phase1-close-2026-11-27`, `training/multisymptom-multidisease-v1`, `research/source-of-truth-2026-11-29`, and `research/three-crop-v1-scope-2026-11-29` have zero unique file paths relative to main; their tree content is older. They remain deletion candidates only.
- No branch deletion was performed because no delete-ref action is exposed.

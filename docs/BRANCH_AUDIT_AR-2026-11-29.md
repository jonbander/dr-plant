# تدقيق فروع Dr.Plant وطلبات السحب — 29 تشرين الثاني 2026

**المستودع:** jonbander/dr-plant  
**main عند التدقيق:** 670a2ae039dedbb536cefb99906e3444375db510  
**نطاق الفحص:** 61 فرعاً حالياً شاملاً main، بعد PR #53 وفتح فرع PR #54؛ المقارنات موضحة حسب لقطة كل عملية.

## النتيجة التنفيذية

- عدد الفروع الحالي: **61** شاملاً main.
- **56 فرعاً متباعداً** بعد PR #53، وفرع PR #54 جديد ahead-only قبل الدمج، وفرعان خلف main، و`gh-pages` بلا سلف مشترك.
- **فرعان متأخران** دون أي التزام متقدم أو ملف مختلف في مقارنة commit:
  - `integration/phase1-close-2026-11-27`: 15 التزاماً خلف main.
  - `training/multisymptom-multidisease-v1`: 19 التزاماً خلف main.
- `gh-pages` لا يملك سلفاً مشتركاً مع main؛ يعامل كخط نشر مستقل ولا يحذف. فحص شجرته كشف 30 مساراً خاصاً به (PWA bundle وملفات ONNX/labels/manifest)، وملف index.html واحداً مختلفاً عن main.
- **تعارض نشر مهم:** commit `a26b494` بتاريخ 2026-11-24 يحتوي `models/plant-disease/manifest.json` على `enabled:true` و3 مسارات مفعّلة (العنب/الحمضيات/البندورة)، وكلها `reviewStatus=candidate` و`pilotMode=true` و`thresholdsReviewed=true`. كود JS المنشور يسمح بنتيجة `possible_match` برسالة «اشتباه بصري تجريبي فقط» عند هذه الحالة؛ إذن هذا تشغيل تجريبي فعلي وليس bundle معطلاً.
- ملف README في gh-pages يصرّح أن النموذج تجريبي، درجاته raw وغير معايرة، ولا يوجد تحقق ساحلي سوري. لكن اسم مسار العنب `french_grape_leaf` يستخدم PlantVillage متعدد المحاصيل وليس بيانات صنف فرنسي محلي، ومسار `citrus_syrian` يعتمد بيانات بستان مغربي؛ الأسماء لا تعني تحققاً محلياً.
- `main` الحالي مختلف: `public/models/plant-disease/manifest.json` يحتوي `enabled:false` وrouter الحالي يضع label mapping على `missing`. لم أؤكد أن نسخة Pages متاحة للعامة حالياً لأن endpoint العام لم يكن قابلاً للتحقق، لذلك أثبت هنا حالة فرع النشر لا حالة استجابة الموقع الحية.
- لا تُعطّل أو تحذف gh-pages بصمت؛ يلزم قرار صريح بشأن إبقاء pilot التجريبي أو تعطيله.
- لا توجد عملية حذف فرع/ref متاحة في اتصال GitHub الحالي. لم يتم حذف أي فرع، ولم يُستخدم update_ref للتحايل على الحذف.

## طلبات السحب والحالة الحالية

- [PR #48](https://github.com/jonbander/dr-plant/pull/48) — **مفتوح**: فرع Morphology V1/V2 والبوابات، 93 ahead / 34 behind، 109 مسارات فريدة، 33 مساراً مختلف المحتوى، 147 مساراً أحدث في main. لا توجد check-runs على رأسه؛ لا تدمجه كاملاً.
- [PR #50](https://github.com/jonbander/dr-plant/pull/50) — **مغلق**: superseded by PR #53. فرعه لا يحتوي مسارات فريدة عن main بعد المصالحة، وبقيت فيه نسخ أقدم ومخاطر سجل النماذج والترخيص.
- [PR #53](https://github.com/jonbander/dr-plant/pull/53) — **مدمج** في `e7a4adf9fe8906196da4206b1c0a63856c0f7fcb`: سجلات المعرفة والنماذج، pHash audits، وتدقيق الفروع.
- [PR #54](https://github.com/jonbander/dr-plant/pull/54) — قيد الإنشاء/المراجعة: ملفات Morphology V2 وAlgeria reference evidence؛ لا يضيف نموذج مرض ولا أوزان إنتاجية.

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
- `integration/phase1-close-2026-11-27`: متأخر 16 التزاماً، صفر مسارات فريدة، و7 ملفات أقدم من main. لا يوجد PR مفتوح له.
- `training/multisymptom-multidisease-v1`: متأخر 20 التزاماً، صفر مسارات فريدة، و16 ملفاً أقدم من main. لا يوجد PR مفتوح له.
- `research/source-of-truth-2026-11-29`: صفر مسارات فريدة واختلاف ملف واحد؛ المحتوى الأساسي ممثل في main بعد PR #51.
- `research/three-crop-v1-scope-2026-11-29`: صفر مسارات فريدة وثلاثة ملفات مختلفة؛ البروتوكول موجود في main بعد PR #51.

هذه قائمة مرشحين وليست حذفاً منفذاً. لم تتوفر عملية delete branch/ref؛ لا نغيّر SHA أو نحرك ref للتحايل. تبقى فروع archive/* محفوظة، كما تبقى الفروع التي تحتوي ملفات فريدة (خصوصاً morphology وpilot وNGLD وPlasmopara وthree-crop scout) حتى مراجعتها أو دمجها.


## Current status after PR #53 merge, PR #50 closure, and PR #54 preparation

- Main commit: `e7a4adf9fe8906196da4206b1c0a63856c0f7fcb`.
- PR #53 merged; PR #50 closed as superseded; PR #48 remains open for unique morphology/gate work; PR #54 contains the selected Vitis/Algeria morphology evidence.
- Current branch refs: 61 including main. At this snapshot: 56 diverged, 1 ahead-only PR #54 branch, 2 behind, and gh-pages unrelated.
- `integration/reconciled-evidence-2026-11-29` now has a tree identical to main (397 files; zero changed or unique paths) and is a strong deletion candidate after PR #53 merge.
- `integration/reference-refresh-2026-11-27` has zero unique paths after PR #53 and PR #50 closure; its safe updates are in main. It has 15 older/different files and is a deletion candidate after final diff review.
- `docs/master-inventory-2026-11-29`, `integration/phase1-close-2026-11-27`, `training/multisymptom-multidisease-v1`, `research/source-of-truth-2026-11-29`, and `research/three-crop-v1-scope-2026-11-29` have zero unique file paths relative to main; their tree content is older. They remain deletion candidates only.
- No branch deletion was performed because no delete-ref action is exposed.


**تنبيه:** لا توجد عملية حذف branch/ref في اتصال GitHub الحالي؛ هذه القائمة ترشح الفروع فقط ولا تدّعي حذفها.

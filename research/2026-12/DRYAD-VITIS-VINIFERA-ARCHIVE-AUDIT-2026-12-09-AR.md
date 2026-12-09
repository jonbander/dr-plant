# تدقيق أرشيف Dryad Vitis vinifera الكامل — 9 ديسمبر 2026

## النتيجة الأساسية
تم تجاوز عائق HTTP 401 عبر نسخة Zenodo مطابقة لأرشيف Dryad الأصلي. تم تنزيل الأرشيف الكامل وفك ضغطه، والتحقق من MD5 وSHA-256، ومطابقة `key.csv` مع الملف الذي زوّد به المستخدم. أصبحت لدينا الآن الصور الأصلية الخمس مجموعات، وليس المفتاح وحده.

## المصدر والترخيص والتحقق
- DOI الأصلي: `10.5061/dryad.g79cnp5mn`.
- نسخة Zenodo: `https://zenodo.org/records/5001792`، تعلن CC0-1.0.
- الأرشيف `Vitis_vinifera_images.tgz`: 2,323,266,660 بايت.
- MD5 المحلي: `e1c622f8bb9c584c0b849c913373f70a` — مطابق للناشر.
- SHA-256 المحلي: `ee50bc6ca94caee684e9cf88859c646f0a263456b75118f2e501a4cfb0061eb1` — مطابق للبصمة المنشورة.
- `key.csv` داخل الأرشيف SHA-256: `3835781e84a141af37c2ffa3f48392c521d7639c879a8500aed338385afb6359`، وهو مطابق تماماً للملف الذي زوّد به المستخدم.

## تدقيق الصور وربط المفتاح
| القياس | النتيجة |
|---|---:|
| الصور | 4,950 |
| صور صالحة للفتح | 4,950 |
| SHA-256 فريدة | 4,950 |
| تكرار SHA مطابق | صفر |
| صور مطابقة إلى key.csv | 4,907 |
| صور بلا مفتاح مطابق | 43 |
| مطابقة ملتبسة | صفر |
| مواقع كروم مميزة بين الصور المطابقة | 2,429 |
| قيم dvit المميزة بين الصور المطابقة | 1,245 |
| تسميات cultivar الخام | 1,096 |
| دول metadata | 53 |

الأبعاد: 4,946 صورة 2048×1536، وثلاث صور 160×120، وصورة واحدة 1536×2048. لا توجد صور تالفة. الصور الـ43 غير المطابقة للمفتاح عُزلت من أي split يعتمد على accession/cultivar.

### مفتاح التجميع الصحيح
اسم الصورة يرمّز block + row + vine، وهذا يطابق `key.csv` في 4,907 صورة. لا تستخدم رقم vine منفرداً. لمهمة morphology، يجب منع تسرب accession باستخدام `dvit`، وليس تقسيم الصور عشوائياً.

## الجزء الفرنسي
- 504 صور فرنسية مطابقة للمفتاح.
- 284 موقع كرمة فرنسي في key.csv، لكنها تمثل 145 قيمة dvit أساسية فقط.
- 272 مجموعة vine مميزة، و125 تسمية cultivar خام.
- لذلك اختيار 150 صورة من 150 موقع كرمة ممكن، لكنه لا يعني 150 accession مستقلاً؛ الدفعة التي جهزناها تضم 145 dvit و150 موقعاً و125 cultivar.

## تقسيم morphology مرشح — دون تدريب
أُنشئ تقسيم 3-fold تجريبي على 284 صورة ضمن 20 cultivar لها 3 dvit على الأقل، مع تجميع كل صور accession الواحد في fold واحد. استُبعدت التسميات المجهولة/الفردية ولم ندمج أخطاء الإملاء بصمت.
| Fold | الصور | مجموعات dvit |
|---|---:|---:|
| 0 | 93 | 25 |
| 1 | 96 | 23 |
| 2 | 95 | 23 |

كل الفئات الـ20 موجودة في كل fold، وتسرب dvit = صفر. هذا split مرشح لمهمة تصنيف cultivar morphology فقط، وليس تشخيص مرض، ولم يُدرّب عليه أي نموذج.

## تدقيق التشابه البصري pHash — تنبيه مهم
- لا توجد تكرارات exact SHA في الصور الـ4,950.
- خوارزمية pHash عند Hamming≤6 أطلقت 2,792 زوجاً، لكنها تبالغ بشدة هنا لأن خلفية lightbox موحدة وشكل الورقة نفسه هو الإشارة المراد تعلمها.
- عند Hamming≤2 بقي 26 زوجاً فقط (واحد مسافة 0 و25 مسافة 2). قسنا تشابه silhouette mask لهذه الأزواج؛ IoU بين 0.622 و0.862، ومتوسط 0.767. هذا تشابه مورفولوجي وليس دليلاً على أن الصور مكررة.
- الزوج الوحيد pHash=0 بين `K1276C` و`L1160B` له silhouette IoU=0.856 وglobal SSIM=0.878؛ أبقيناه للمراجعة البشرية ولم نحذفه أو ندمج accession.
- القرار: لا تستخدم pHash≤6 كشرط dedupe لهذا المصدر؛ اعتمد SHA-256 الدقيق و`dvit` grouping، واحتفظ بأزواج pHash المنخفضة كقائمة مراجعة فقط.

## 150 قناع ورقة مرشحاً — ليس Gold بعد
جهزنا 150 صورة فرنسية من 150 موقع كرمة مختلفاً، تغطي 145 dvit و125 cultivar. أنشأنا أقنعة leaf silhouette تلقائية بطريقة Otsu grayscale، ثم قارناها بطريقة مستقلة تعتمد median لون الخلفية من الحواف وOtsu على مسافة اللون:
- متوسط استقرار Otsu بين thresholds ±5: IoU=0.9966.
- متوسط اتفاق Otsu مع طريقة background-color: IoU=0.9972؛ أدنى IoU=0.9660؛ لا توجد حالة أقل من 0.95.
- هذا اتفاق خوارزمي قوي، لكنه لا يعادل مراجعتين بشريتين أو حكماً خبيراً.
- **المقبول كـGold Masks حتى الآن: صفر.** كل 150 قناعاً `preannotation_candidate`، ومراجعة reviewer 1 وreviewer 2 والتحكيم ما زالت `PENDING`.

### مكان الحزمة في Box
- المجلد: `/workspace/research-data/dryad-vitis-zenodo/goldmask-candidates/`.
- ZIP للمشاركة: `/workspace/research-data/dryad-vitis-zenodo/dryad-french-150-leafmask-candidates-2026-12-09.zip` (50 MB)، ويحتوي الأقنعة، النسخ الملونة، masks الخلاف، overlays، contact sheets، صفحة مراجعة HTML تعمل دون اتصال وتصدر CSV، والـmanifest.

## نطاق الاستخدام
هذه صور controlled/backlit lightbox لتوصيف morphology/cultivar، وليست صور أمراض حقلية ولا تحمل disease labels. تصلح لتطوير فرع الشكل/العروق والتعرف على الصنف، ولا يجوز خلطها مع بيانات تشخيص المرض أو الادعاء بأنها تحقق أداءً حقلياً.

## القرار
**APPROVED كمصدر morphology مرجعي فقط؛ NO-GO للتدريب الجديد قبل إغلاق Phase 0.** بقيت مراجعة بشرية مزدوجة للأقنعة، معالجة الـ43 صورة غير المرتبطة بالمفتاح، وتوثيق قرار الخبير. لا نفعّل أو نغيّر أي نموذج إنتاجي.

## الملفات
- `dryad-vitis-full-audit.json`
- manifests كاملة مقسمة حسب المجلد في `dryad-vitis-morphology/dryad-vitis-image-manifest-I.csv` حتى `...-V.csv`; النسخة الموحدة وملفات pHash الخام محفوظة خارج Git في Box: `/workspace/research-data/dryad-vitis-zenodo/audit/`.
- `dryad-vitis-morphology/dryad-vitis-cultivar-morphology-3fold-candidate.csv`
- `dryad-vitis-morphology/dryad-vitis-cultivar-morphology-3fold-summary.json`
- `dryad-vitis-phash-low-distance-review.csv`
- `dryad-vitis-phash-low-distance-review.json`
- `dryad-french-leafmask-candidate-manifest.csv` وملخصه داخل حزمة Box المذكورة أعلاه.

## المصادر
- Dryad DOI: https://doi.org/10.5061/dryad.g79cnp5mn.
- Zenodo mirror: https://zenodo.org/records/5001792 (CC0-1.0).
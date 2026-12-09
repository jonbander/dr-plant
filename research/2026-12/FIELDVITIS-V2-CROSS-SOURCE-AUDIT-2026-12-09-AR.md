# FieldVitis V2 — تدقيق المصدر والتكرار (9 ديسمبر 2026)

## القرار
**لا يُقبل كمجموعة مستقلة للتقييم أو التدريب حالياً.** نزلنا أرشيف Zenodo V2 وفحصنا الصور الـ555 وبصماتها، ثم قارناها مباشرةً مع مصادر Dr.Plant الموجودة: GVLiD V5 الأصلي، ESCA Mendeley V1، وPlantDoc.

## سلامة الملف
- Zenodo V2 يعلن 555 صورة: 39 Black_rot و200 Esca و158 Healthy و158 Leaf_blight، مع ترخيص CC BY 4.0.
- 555 صورة قابلة للفتح، 555 SHA-256 فريدة، ولا توجد تكرارات مطابقة داخل الحزمة.
- فحص pHash داخل FieldVitis لم يجد أزواجاً مرشحة عند Hamming ≤6.

## اكتشاف المصدر الحقيقي للصور
| فئة FieldVitis | العدد | تطابق SHA مع مصدر سابق |
|---|---:|---:|
| Black_rot | 39 | 17 مع GVLiD + 20 مع PlantDoc + 2 غير محسومة |
| Esca | 200 | 200 مع ESCA Mendeley V1 |
| Healthy | 158 | 72 مع ESCA Mendeley V1 + 86 غير محسومة |
| Leaf_blight | 158 | 158 مع GVLiD V5 |

هذه أعداد تطابق لكل فئة؛ التكرارات بين المصادر ليست إضافات مستقلة.

### تضارب تسمية Leaf_blight
كل الصور الـ158 في مجلد `Leaf_blight` مطابقة تماماً لصور موجودة في GVLiD V5. لكن `metadata.json` الأصلي لـGVLiD يضع 157 منها ضمن Healthy وواحدة ضمن Esca. لذلك لا يجوز استعمال هذه الصور كأمثلة Leaf blight؛ هذا تكرار لتسمية مجلد غير موثوقة سبق أن كشفنا تبديلها مع Healthy.

### Black rot
- 17 صورة تطابق GVLiD V5، وتسمية metadata الأصلية لها Black Rot.
- 20 صورة تطابق PlantDoc تماماً.
- بقيت صورتان لا تطابقان SHA لأي من هذه المصادر الثلاثة. لا يوجد في الأرشيف lineage لكل صورة، لذلك لا نعرف مصدرهما ولا نعدهما ground truth مستقلاً.

### Esca وHealthy
- كل صور Esca الـ200 مطابقة لصور ESCA Mendeley V1 الذي سبق رفضه للتدريب بسبب camera/source confounding؛ إعادة تجميعها في FieldVitis لا تزيل هذا التحيز.
- 72 صورة Healthy تطابق ESCA Mendeley V1؛ بقيت 86 صورة لا تطابق SHA للمصادر الثلاثة المفحوصة، لكن لا يوجد مصدر لكل صورة.

## التشابه البصري عبر المصادر
- 184 زوج pHash مرشحاً بين FieldVitis وGVLiD عند Hamming ≤6: 182 بمسافة صفر، وواحد بمسافة 2، وواحد بمسافة 4. تشمل 17 من فئة Black_rot و167 من مجلد Leaf_blight.
- 20 زوجاً بين FieldVitis وPlantDoc، كلها Black_rot وبمسافة pHash صفر؛ تطابق SHA أكد أنها الصور نفسها.
- لم نستخدم هذه الصور كبيانات جديدة عند احتساب أي نتيجة تدريب.

## الخلاصة العملية
FieldVitis V2 ليس 555 صورة جديدة. هو تجميع لمصادر موجودة: ESCA Mendeley وPlantDoc وGVLiD. وبحسب المقارنة الحالية، 467 صورة لها تطابق SHA في واحد على الأقل من المصادر الثلاثة؛ بقيت 88 صورة فقط بلا تطابق exact (2 Black_rot و86 Healthy)، لكن lineage لكل صورة مفقود. لذلك لا نضيفه إلى train/test الآن، ولا نسمح أن يرفع أعداد GVLiD أو ESCA اصطناعياً. يمكن الاحتفاظ بالـ88 كمرشحات مراجعة مصدر/خبير فقط، وليس كبيانات مؤكدة.

## الملفات
- `fieldvitis-v2-audit.json`: الملخص المهيكل.
- `fieldvitis-v2-cross-source-manifest.csv`: كل صورة مع SHA ومصدر التطابق.
- `fieldvitis-v2-phash-manifest.csv` و`fieldvitis-v2-phash-pairs.csv`: فحص التشابه الداخلي.
- `plantdoc-phash-report.json` و`plantdoc-phash-pairs.csv`: فحص PlantDoc.

## المصادر
- Zenodo FieldVitis V2: https://doi.org/10.5281/zenodo.17307846 (CC BY 4.0؛ 555 صورة؛ يجمع ESCA وPlantDoc وGrape Disease/GVLiD).
- GVLiD V5: https://doi.org/10.17632/wkymf8bhcg.5.
- ESCA Mendeley V1: https://doi.org/10.17632/89cnxc58kj.1.
- PlantDoc: https://github.com/pratikkayal/PlantDoc-Dataset.
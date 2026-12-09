# Dryad Vitis vinifera morphology bundle — 2026-12-09

هذا المصدر معتمد كمرجع **morphology/cultivar فقط**، وليس مصدراً لتشخيص الأمراض.

## محتويات المستودع
- `dryad-vitis-french-image-manifest.csv`: 504 صور فرنسية مع SHA-256 ومطابقة key.csv.
- `dryad-vitis-image-manifest-I.csv` إلى `dryad-vitis-image-manifest-V.csv`: manifest كامل الصور الـ4,950 مقسّم حسب مجلد المصدر لتسهيل المزامنة.
- `dryad-vitis-cultivar-morphology-3fold-candidate.csv` وملخصه: split مرشح 3-fold على 284 صورة و20 cultivar و71 dvit، مع منع dvit leakage.
- `dryad-french-leafmask-candidate-manifest.csv` وملخصه: 150 قناعاً آلياً مرشحاً، 150 موقع vine و145 dvit و125 cultivar.

## ملفات الصور والأقنعة
الأرشيف الكامل والصور والأقنعة موجودة في Box:
- الأرشيف الأصلي المستخرج: `/workspace/research-data/dryad-vitis-zenodo/extracted/Vitis_vinifera_images/`
- أقنعة ومراجعة الـ150: `/workspace/research-data/dryad-vitis-zenodo/goldmask-candidates/`
- حزمة المراجعة ZIP (50 MB، تتضمن صفحة `review.html` تعمل دون اتصال وتصدر CSV): `/workspace/research-data/dryad-vitis-zenodo/dryad-french-150-leafmask-candidates-2026-12-09.zip`

`mask_path` في manifest نسبي إلى جذر ZIP، ويمكن فتحه بعد فك الحزمة. الأقنعة الحالية preannotations فقط؛ لم تكتمل مراجعة reviewer 1 أو reviewer 2 أو adjudication. **Gold masks accepted = 0**. افتح `review.html` بعد فك ZIP في Chrome على الهاتف، واختر دور المراجع وسجّل القرارات ثم صدّر CSV لإعادته للفريق.

## تحذير
الصور controlled/backlit lightbox وليست صور أمراض حقلية. لا تستخدم لتدريب أو تقييم تشخيص مرض نباتي، ولا تخلطها مع بيانات disease classification.

التقرير الكامل: `research/2026-12/DRYAD-VITIS-VINIFERA-ARCHIVE-AUDIT-2026-12-09-AR.md`.
# تشغيل تجربة Dr.Plant على GPU مجاني (Google Colab)

**الحالة: مسار تشغيل مُجهّز؛ التدريب الفعلي لم يُنفّذ بعد.** لا تُستخدم هذه الوثيقة لتجاوز Phase 0 أو لإعلان دقة حقلية.

## لماذا Colab؟
يعمل Colab من متصفح الهاتف/الكمبيوتر ويتيح جلسة GPU مجانية عند توفرها؛ تخصيص GPU ليس مضموناً ويخضع لحدود المنصة. افتح دفتر التشغيل من `notebooks/research/DrPlant_Free_GPU_SSL_Distillation.ipynb`، ثم من Runtime اختر GPU. لا يتطلب مفتاح API مدفوعاً.

## الحالة الفعلية للمتطلبات
- سكربت التجربة `scripts/research/train_ngld_self_supervised_distillation.py` يهيئ طالباً من أوزان NGLD المعلم، ويستخدم صور train غير المصنفة، ثم يقيس الاحتفاظ على test مرة واحدة.
- مرجع المعلم: `results/ngld-v5/model-output/best-model.pt`.
- manifest الموجود `results/ngld-v5/training-manifest.csv` لا يحتوي كل أدلة Phase 0 الموقعة المطلوبة: إثبات هوية المجموعة البيولوجية، سجل دليل الوسم، split manifest المتوافق، ملفات التوقيع، profile الترخيص والتسليم والتصنيف، والتدقيق الموقّع للنسخ القريبة.
- ملف الثقة العام `config/training-gate/trusted-ed25519-public.pem` غير موجود في main. هذا قرار fail-closed مقصود.
- لا تُنشئ بيانات إثبات أو توقيعات اصطناعية لتجاوز هذه النواقص. لا تنشر المفتاح الخاص في GitHub أو دفتر Colab أو ملفات البيانات.

## ترتيب تجهيز التشغيل
1. مالك المشروع ي provision مفتاح Ed25519 عام معتمد داخل مسار الثقة عبر PR مُراجع، ويحفظ الخاص خارج المستودع.
2. استعادة صور NGLD الأصلية محلياً/على Drive من المصدر المرخص، والتحقق من hashes مع manifest الحالي. لا يكفي CSV وحده.
3. إعداد مجموعة أدلة Phase 0 الحقيقية: dataset profile، delivery manifest، split manifest، taxonomy map، label-evidence، group-identity evidence، near-duplicate audit وحلول مراجعتها، وتوقيع كل ملف بالخاص المعتمد. الملف المقروء من المدرّب يجب أن يجمع أعمدة المدرّب المطلوبة وأعمدة الحارس المطلوبة معاً، وبنفس مسارات الصور وlabels/groups/splits.
4. تشغيل preflight في الدفتر؛ أي NO-GO يعني إيقافاً، لا تعديل الحارس لتخطيه.
5. عند RESEARCH-GO فقط، نفّذ التجربة على GPU، واحفظ المرشح والmetrics في Drive، ثم انسخ النتائج إلى فرع تجريبي منفصل مع hashes.
6. لا دمج للتطبيق أو تفعيل manifest الإنتاجي. قبول المرشح يتطلب عدم تراجع accuracy وmacro-F1، مراجعة per-class، ومجموعة مستقلة حقلياً لاحقاً.

## أمر التدريب المقيد
صيغة الأمر (استبدل المسارات بالملفات الفعلية الموقعة فقط):

```bash
python scripts/research/train_ngld_self_supervised_distillation.py \
  /content/drive/MyDrive/DrPlant/data/ngld_images \
  /content/drive/MyDrive/DrPlant/phase0/signed_combined_split_manifest.csv \
  results/ngld-v5/model-output/best-model.pt \
  --training-profile /content/drive/MyDrive/DrPlant/phase0/profile.json \
  --training-profile-signature /content/drive/MyDrive/DrPlant/phase0/profile.sig \
  --training-data-root /content/drive/MyDrive/DrPlant/data/ngld_images \
  --out /content/drive/MyDrive/DrPlant/runs/ngld-ssl-distill-v1 \
  --epochs 8 --batch-size 32 --unfreeze-last-blocks 2
```

ملاحظة: الحارس يقرأ المفتاح العام المعتمد من جذر repo، ويثبت أن data-root وsplit manifest هما بالضبط المذكوران في profile الموقّع. ملفات التوقيع والبيانات يجب أن تكون حقيقية، ومراجعة الترخيص والبيانات تسبق التدريب.

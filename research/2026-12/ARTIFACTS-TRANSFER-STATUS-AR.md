# حالة نقل الأوزان إلى GitHub — 2026-12-09

المخرجات الثنائية التالية موجودة فعلياً في مساحة Box المحلية داخل المستودع `/workspace/dr-plant`، ومثبتة محلياً ضمن commit `efaf3d3155ea78f7b3b406a2fd7252f08e1bf516` وما تلاه من تغييرات محلية:

- `results/hermos-v2-multilabel-exploratory-2026-12-09/best-model.pt`
- `results/hermos-v2-multilabel-exploratory-2026-12-09/hermos-multilabel-mobilenetv3-small.onnx`
- `results/portela-grape-v1-finetune-from-hermos-2026-12-09/best-model.pt`
- `results/portela-grape-v1-finetune-from-hermos-2026-12-09/portela-grape-five-class-mobilenetv3-small.onnx`

تمت مزامنة التقارير والـ manifests والتسميات والمقاييس وسكربتات التدريب والتحقق إلى فرع GitHub البحثي عبر موصل GitHub. لكن `git push` من Box فشل لأن gh غير مسجل الدخول، ولذلك لم تُرفع ملفات الأوزان الثنائية إلى GitHub بعد. لا تعتبر وجود SHA256 في GitHub دليلاً على أن ملف الوزن نفسه موجود هناك.

الأوزان محفوظة في Box؛ يلزم استعادة اعتماد GitHub داخل Box أو رفع الملفات الثنائية بطريقة موثوقة قبل اعتبار GitHub نسخة كاملة قابلة للتنزيل من النموذج.


أضيفت أيضاً مخرجات تجربة full-unfreeze البديلة محلياً في Box:
- `results/portela-grape-v1-full-unfreeze-refinement-2026-12-09/best-model.pt`
- `results/portela-grape-v1-full-unfreeze-refinement-2026-12-09/portela-grape-five-class-full-unfreeze.onnx`

هذه الملفات الثنائية أيضاً لم تُرفع إلى GitHub حتى الآن.
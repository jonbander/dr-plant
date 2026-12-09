# Dr.Plant training-loop status — 2026-12-09

## Completed training cycles

### 1) HERMOS V2 multi-label specialist
- Resumed from epoch 4 to epoch 8, preserving the epoch-4 checkpoint backup.
- 490 images; train/validation/test = 341/75/74; pHash groups only.
- Best validation Macro-F1 0.6441; test Macro-F1 0.5300; test exact match 0.2703.
- ONNX/PyTorch parity passed on 74 test images (max absolute logit difference 1.08e-5).
- External Portela stress probe on 5,267 field images: direct mapped F1 was 0.220 Downy, 0.369 Healthy, 0.285 Powdery. 89.4% of Esca Complex and 95.5% of Erineum Mite images triggered at least one known label. This is a severe open-set/cross-domain failure.
- Decision: keep research-only; do not route as diagnosis.

### 2) Portela five-class field specialist
- Fine-tuned from HERMOS features; 5,255 images after 12 duplicate/conflict exclusions.
- Date/pHash-group split: train 2,725 / validation 795 / test 1,735; 9/3/4 groups. No verified vineyard/plant/session identities.
- 12 epochs total; best validation Macro-F1 0.4809 (epoch 10). Test accuracy 0.4801; Macro-F1 0.5125.
- Per-class test F1: Downy 0.335, Esca 0.697, Erineum 0.547, Healthy 0.474, Powdery 0.509. Esca precision 0.567 only.
- ONNX/PyTorch parity passed on all 1,735 test images (max absolute logit difference 2.04e-5).
- Decision: separate research specialist; no production or public runtime distribution because image/model redistribution rights and expert label review are unresolved.

## What was integrated

- Both candidates registered separately in `data/model-evidence-registry.json`.
- Training manifests, scripts, model manifests, labels, metrics, ONNX parity reports and SHA256 files are stored under their `results/` and `research/2026-12/` paths.
- HERMOS multi-label sigmoid model is intentionally not sent through the app's single-label softmax classifier.
- Portela softmax model is technically compatible with the current classifier, but it is not copied into `public/research-models` or added to the app router until rights are verified.
- Production model remains disabled; `labels.json` remains empty.

## Current assessment

Training now happens in a repeated cycle, but these two cycles do not yet create an expert grape diagnostician. The bottleneck is not the ability to optimize weights: it is source-domain shift, uncertain labels, missing biological group identifiers, and open-set confusion. Next model improvement must use expert-reviewed field labels and independent vineyard/site provenance, not simply more epochs on the same weak labels.


### 3) Full-network refinement ablation
- جرى فتح جميع طبقات Portela candidate بمعدلات تعلم منخفضة لمدة 6 عصور.
- أفضل Validation Macro-F1 = 0.4769، أقل من النسخة الأب 0.4809؛ لذلك لم يتم اختيارها.
- Test Macro-F1 الاستكشافي = 0.5438، لكن مجموعة الاختبار سبق الاطلاع عليها خلال دورة التطوير، فلا يُستخدم هذا الرقم لتجاوز قرار التحقق.
- ONNX parity نجح على 1,735 صورة (max abs difference 2.86e-5).
- القرار: حفظها كـ ablation فقط، والاحتفاظ بنسخة Portela السابقة كمرشح أفضل حسب التحقق.
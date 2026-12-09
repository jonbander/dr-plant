# Portela field grape fine-tuning from HERMOS — 2026-12-09

## What ran

A second training cycle fine-tuned the preserved HERMOS V2 MobileNetV3-Small feature extractor on the Portela North Portugal field grape dataset. It ran 12 total epochs on CPU, resuming from the epoch-8 checkpoint to epochs 9–12. The best checkpoint was selected by validation Macro-F1 (epoch 10).

## Data and split

- 5,255 images retained from 5,267 after conservative duplicate handling.
- 12 records excluded: same-label exact/near duplicate copies were deduplicated; both members of one cross-label duplicate pair were quarantined.
- Train 2,725 / validation 795 / test 1,735.
- Split groups use capture date and merged pHash-linked dates; train 9 groups, validation 3, test 4. This is not verified vineyard/plant/session independence.
- Classes: Downy Mildew, Esca Complex, Erineum Mite, Healthy, Powdery Mildew.

## Transfer learning

Initialized from the HERMOS multi-label checkpoint. Only semantically exact output rows for Downy Mildew, Healthy and Powdery Mildew were copied into the new five-class head. Esca Complex and Erineum Mite rows were initialized separately. HERMOS `dead arm` was not mapped to Esca, and generic `Mites` was not mapped to Erineum Mite.

## Results

| Metric | Result |
|---|---:|
| Best validation Macro-F1 | 0.4809 |
| Test accuracy | 0.4801 |
| Test Macro-F1 | 0.5125 |

Per-class test F1: Downy Mildew 0.335 (323 samples), Esca Complex 0.697 (75), Erineum Mite 0.547 (218), Healthy 0.474 (412), Powdery Mildew 0.509 (707). Downy and Healthy confusions remain substantial. Esca recall is high but precision is only 0.567, so many predictions are false positives.

The test split was inspected once after epoch 8 during iterative work; later training decisions were based on the validation trend, not the test score. Treat the final test result as an exploratory estimate, not a pristine final benchmark.

## ONNX

ONNX Runtime CPU and PyTorch logits were compared over all 1,735 test images using dynamic batches. See `onnx-validation.json` for the measured maximum absolute difference and PASS/FAIL. This verifies export parity only.

## Decision and integration

Registered as a separate research expert in the model evidence registry. It is not placed in `public/research-models` or the app router because the image-package redistribution rights are still not verified and labels have not been independently reviewed by a plant pathologist. The existing app's source-candidate mechanism can support this softmax output later, but serving the weights before the rights gate is closed would be premature. Production remains disabled.

## Limits

- Dataset-provided labels are not independently expert-confirmed by Dr.Plant.
- Only 16 merged date groups; no verified vineyard or plant identity.
- Strong acquisition-date/class imbalance is present in the source and can still be learned.
- This is a Portuguese source-domain model, not Syrian coastal field validation.
- No calibrated confidence or open-set rejection.


## Refinement ablation: full-network unfreezing

جُرّب فتح الشبكة كاملة مع معدلات تعلم تفاضلية منخفضة (features 2e-6 وclassifier 1e-5) لمدة 6 عصور، بدءاً من أفضل أوزان النسخة السابقة. أفضل Validation Macro-F1 بلغ 0.4769، وهو أقل قليلاً من النسخة الأب 0.4809؛ لذلك لم نستبدل النسخة المختارة بناءً على الاختبار. سجل الاختبار الاستكشافي للنسخة الكاملة 0.5438 Macro-F1 و0.5078 accuracy، لكنه سبق الاطلاع على مجموعة الاختبار أثناء هذه الدورة، فلا يُستخدم لاختيار النموذج. ONNX parity نجح على 1,735 صورة (أقصى فرق 2.86e-5). المخرجات محفوظة في `results/portela-grape-v1-full-unfreeze-refinement-2026-12-09/` كاختبار بديل لا كنسخة معتمدة.


## Refinement ablation: full-network unfreezing

جُرّب فتح الشبكة كاملة مع معدلات تعلم تفاضلية منخفضة (features 2e-6 وclassifier 1e-5) لمدة 6 عصور، بدءاً من أفضل أوزان النسخة السابقة. أفضل Validation Macro-F1 بلغ 0.4769، وهو أقل قليلاً من النسخة الأب 0.4809؛ لذلك لم نستبدل النسخة المختارة بناءً على الاختبار. سجل الاختبار الاستكشافي للنسخة الكاملة 0.5438 Macro-F1 و0.5078 accuracy، لكنه سبق الاطلاع على مجموعة الاختبار أثناء هذه الدورة، فلا يُستخدم لاختيار النموذج. ONNX parity نجح على 1,735 صورة (أقصى فرق 2.86e-5). المخرجات محفوظة في `results/portela-grape-v1-full-unfreeze-refinement-2026-12-09/` كاختبار بديل لا كنسخة معتمدة.
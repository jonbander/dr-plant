# الجرد الرئيسي الشامل لمشروع Dr.Plant

**تاريخ اللقطة:** 2026-11-29  
**المستودع:** `jonbander/dr-plant`  
**الفرع المرجعي:** `main`  
**Commit الأساس:** `670a2ae039dedbb536cefb99906e3444375db510`  
**نطاق هذا الملف:** جرد GitHub الفعلي + حالة التدريب المسجلة؛ لا يدعي مطابقة Drive الحية.

> هذه الوثيقة هي لوحة الجرد التنفيذية. سجل النماذج المنظم `data/model-evidence-registry.json` يبقى مرجع التفاصيل الآلية، وهذه الصفحة تربط نتائجه بملفات الأوزان الفعلية الموجودة في شجرة GitHub.

## 1. الحالة التنفيذية المختصرة

| السؤال | الحالة الحالية |
|---|---|
| هل يوجد نموذج تشخيص إنتاجي مفعّل على main؟ | **لا** — `public/models/plant-disease/manifest.json` يحتوي `enabled: false` وملف التسميات الإنتاجي فارغ؛ لكن فرع `gh-pages` يحتوي pilot بحثياً مفعّلاً يجب تمييزه عن الإنتاج |
| هل توجد نماذج مدرّبة؟ | نعم، عدة نماذج بحثية منفصلة للمحاصيل/المهام المختلفة |
| هل توجد أوزان على GitHub؟ | نعم — تم رصد **44 ملفاً ثنائياً** من الأنواع `.pt/.onnx/.onnx.data/.zip` في شجرة `main`؛ التفاصيل أدناه |
| هل Drive مطابق ومتحقق؟ | **غير محسوم** — لا توجد جلسة Drive حية في هذه المراجعة؛ لا يصح اعتبار أي نسخة مفقودة أو مطابقة |
| هل الجوز مدرّب؟ | لا يوجد نموذج جوز مخصص مثبت؛ الحالة `NO MODEL / DATA REQUIRED` |
| هل أُنجز اختبار حقلي مستقل على الساحل السوري؟ | لا يوجد دليل موثق على اجتياز أي مرشح لهذا الشرط |
| هل الأوزان قابلة للخلط؟ | لا — لا تدمج أوزاناً أو درجات أو مقاييس بين مهام/وسوم/مصادر غير متوافقة |

## 2. سجل النماذج والنتائج المسجلة

الأرقام التالية من `data/model-evidence-registry.json` كما هي، وليست مقارنة عادلة بين النماذج؛ اختلاف البيانات والمهام والتقسيمات يمنع ترتيبها على أنها منافسة واحدة.

| المعرف | المهمة | حجم مجموعة البيانات المسجل | الفئات | Test accuracy | Macro-F1 | الحالة | مسار النتائج/الأصول |
|---|---|---:|---:|---:|---:|---|---|
| `plantvillage-full-v2` | multi-crop leaf disease classification | 54304 | 38 | 89.36% | 86.68% | `research_only_source_domain` | `results/multicrop-plantvillage-v2/model-output-refined/` |
| `plantvillage-subset-v1` | multi-crop leaf disease classification | 2660 | 38 | 79.08% | 78.30% | `research_only_superseded_baseline` | `results/multicrop-plantvillage-v1/model-output/` |
| `ngld-v5` | grape leaf disease classification | 2389 | 4 فئات | 74.06% | 66.93% | `research_only_grouped_visual_similarity_split` | `results/ngld-v5/` |
| `gvlid-v5-esca-healthy-curated` | grape Esca vs healthy research classification | 1323 | 2 فئات | 99.43% | 99.29% | `research_only_source_specific_requires_replication` | `results/gvlid-v5-clean-2class/ (best-model.pt, ONNX + external .onnx.data, metrics, test report); per-image split reconstruction: research/2026-11/gvlid-v5/split-manifest.csv` |
| `plasmopara-v2` | grape downy mildew-like disease vs healthy exploratory classification | 280 | 2 فئات | 73.81% | 73.79% | `research_only_license_unverified_source_confounding` | `aggregate metrics only; model weights and ONNX withheld pending Zenodo Rights confirmation` |
| `citrus-field-v3` | citrus leaf symptom classification | 610 | 4 | 86.57%* | 85.76%* | `research_only_split_integrity_fail_requires_reaudit` | `results/citrus-field-v3/` |
| `lemon-v3` | lemon leaf disease/pest image classification | 17586 | 18 | 72.06% | 67.46% | `research_only_image_level_split_metrics_reconciliation_needed` | `results/lemon-v3/` |
| `multi-fruit-v1` | mixed fruit leaf state/disease/pest exploratory classification | 2308 | 18 | 65.96% | 63.89% | `research_only_mixed_taxonomy` | `results/multi-fruit-v1/` |
| `vitis-morphology-pilot` | French grape cultivar/morphology recognition, not disease diagnosis | 127 | 14 | — | — | `research_only_controlled_image_domain` | `research pilot documented in training coverage; not an app disease model` |
| `citrus-leaf-disease-zenodo-v1-image-split-2026-11-22` | citrus leaf abnormality classification (three abnormal classes; no healthy class) | 1863 | 3 فئات | 98.93% | 98.01% | `research_only_license_unverified_artifact_not_redistributed` | `results/citrus-leaf-disease-zenodo-v1/metrics.json (aggregate metrics only; weights/ONNX withheld)` |
| `esca-mendeley-v1-image-split-2026-11-22` | grape Esca vs healthy source-specific classification | 1768 | 2 فئات | 99.62% | 99.62% | `research_only_image_level_no_biological_groups` | `results/esca-mendeley-v1/` |
| `multi-fruit-original-v1-image-split-2026-11-22` | mixed multi-crop leaf condition/state classification | 2080 | 18 فئة موصوفة نصياً | 91.96% | 90.52% | `research_only_mixed_taxonomy_image_level` | `results/multi-fruit-original-v1/` |
| `ngld-mendeley-v5-image-split-2026-11-22` | Niphad grape leaf four-class source classification | 2389 | 4 فئات | 98.29% | 97.96% | `research_only_image_level_not_vineyard_independent` | `results/ngld-mendeley-v5/` |
| `plasmopara-zenodo-v2-image-split-2026-11-22` | grape Plasmopara-like disease vs healthy source classification | 280 | 2 فئات | 95.24% | 95.23% | `research_only_license_unverified_artifact_not_redistributed` | `results/plasmopara-zenodo-v2/metrics.json (aggregate metrics only; weights/ONNX withheld)` |
| `grape-leaf-health-mendeley-v1-five-class-baseline` | grape leaf five-class classification | 2,574 unique | 5 فئات | 61.17% | 55.08% | `research_only_grouped_visual_similarity_split_single_source` | `results/grape-morphology-fusion-2026-11-26/grape-leaf-health-teacher-best.pt` |
| `grape-leaf-continual-finetune-candidate-2026-11-26` | grape leaf five-class incremental fine-tuning | 2,574 unique | 5 فئات | — (لم يُعد الاختبار) | — (لم يُعد الاختبار) | `research_only_validation_only_no_independent_test` | `results/grape-morphology-fusion-2026-11-26/grape-leaf-continual-finetune-candidate.pt` + ONNX opset 17 |

**قراءة مهمة للحالات:**
- `research_only` تعني تجربة بحثية وليست تشخيصاً معتمداً.
- المقاييس المرتفعة على تقسيم صوري أو مصدر واحد لا تثبت التعميم على الساحل السوري.
- `plasmopara-v2` و`citrus-leaf-disease-zenodo-v1-image-split` و`plasmopara-zenodo-v2-image-split` لها مقاييس مسجلة فقط؛ الأوزان محجوبة/غير موزعة بسبب حالة الترخيص أو التحيزات.
- `vitis-morphology-pilot` مهمة صنف/مورفولوجيا وليست تشخيص مرض.
- مرشح grape continual fine-tune مسجل الآن كسجل مستقل؛ له وزن PyTorch وONNX مُصدّر ومتحقق parity على validation، لكن لا يملك اختباراً مستقلاً خاصاً به ولا اختبار Android أو تحققاً سورياً.

## 3. الملفات الثنائية الفعلية الموجودة في GitHub

تم استخراج القائمة من Git tree على `main` بتاريخ هذه اللقطة. الحجم بالبايت، وSHA هنا هو **Git blob SHA** وليس SHA-256 للملف. لا تستخدمه كبديل عن بصمة SHA-256.

| المسار | الحجم (bytes) | Git blob SHA |
|---|---:|---|
| `public/assets/aistudio/plant-doctor-android-build_f7ce4594.zip` | 450,918 | `c489d743e8c51cef7180ea9dfee9d70d5a508020` |
| `research/models/archive/grape-esca-pilot-v0.1.0.onnx` | 6,350,131 | `0ca8b1b22baf683acca76f4e40fa5f7243426472` |
| `results/archive/previous/DrPlant-Full-Multicrop-v2-Results.zip` | 30,493,521 | `0df70c0dc6d149b0ba0b9747acfe3dcd76ee115b` |
| `results/archive/research-clone-2026-11-26/lemon-v3/best-model.pt` | 6,267,717 | `8354253410057d20dab94a57f1840496910caa18` |
| `results/archive/research-clone-2026-11-26/lemon-v3/lemon-v3-mobilenetv3-small.onnx` | 304,221 | `8d6ec81717a4f19f9889c26538fbf3a003497b01` |
| `results/archive/research-clone-2026-11-26/lemon-v3/lemon-v3-mobilenetv3-small.onnx.data` | 6,118,688 | `2227560193d737cc3e67c3db0274a7c355553cbf` |
| `results/citrus-field-v3/best-model.pt` | 6,210,117 | `3231bd903e457612c1a8c9b0c4f62ce842b458e9` |
| `results/citrus-field-v3/citrus-field-v3-mobilenetv3-small-embedded.onnx` | 6,358,335 | `92fbca7f9b73d256e04638e4d356928badd016db` |
| `results/citrus-field-v3/citrus-field-v3-mobilenetv3-small.onnx` | 304,848 | `ce77c173eb2bd5c8cdf8fb62ca9042065ff9e115` |
| `results/citrus-field-v3/citrus-field-v3-mobilenetv3-small.onnx.data` | 6,061,344 | `ef7e87f796a59c1fc96819c8d3ae615a5ce2bf43` |
| `results/citrus-field-v3/training-checkpoint.pt` | 20,015,599 | `e47ebe586f66ddf12d1f13fdef4c7bc0dddbb25e` |
| `results/esca-mendeley-v1/best-model.pt` | 6,210,949 | `93a2874eea3f63f184087b36f2d65f271390d30d` |
| `results/esca-mendeley-v1/esca-mobilenetv3-small.onnx` | 6,089,247 | `09e7fe6e137f2f8b69b917e24c631f9fd1375f57` |
| `results/grape-morphology-fusion-2026-11-26/grape-leaf-continual-finetune-candidate-160.onnx` | 6,101,549 | `566fa5303f8e1ed1d74d0ababcf2ab284d6ed7a6` |
| `results/grape-morphology-fusion-2026-11-26/grape-leaf-continual-finetune-candidate.pt` | 6,224,365 | `32cf7335e3a992891478eb627c7617bfe7e457b8` |
| `results/grape-morphology-fusion-2026-11-26/grape-leaf-health-teacher-best.pt` | 6,211,753 | `c9b0fc16448fa4c6d5424ffa1e40dca7fe4d5185` |
| `results/gvlid-v5-clean-2class/best-model.pt` | 6,199,401 | `af314a1d0710354dc9bb37db24a371a5df03b007` |
| `results/gvlid-v5-clean-2class/gvlid-esca-healthy-mobilenetv3-small.onnx` | 305,117 | `11e149f242485ee0387515d641061bb88d5b55ca` |
| `results/gvlid-v5-clean-2class/gvlid-esca-healthy-mobilenetv3-small.onnx.data` | 6,053,152 | `5978eeaaad8cec653746692e7636f8c66daad732` |
| `results/lemon-v3/DrPlant-Lemon-V3-Refined-2026-11-25.zip` | 11,670,311 | `6981f688ec1b43af28c568ef2b97294319032c33` |
| `results/lemon-v3/best-model.pt` | 6,267,717 | `4adc78dd630971f1a9439bc0ca861aaef4ce2238` |
| `results/lemon-v3/lemon-v3-mobilenetv3-small-embedded.onnx` | 6,415,735 | `5cb0071b56780d8e061bd089c1a6beb6f184be65` |
| `results/lemon-v3/lemon-v3-mobilenetv3-small.onnx` | 304,221 | `040ce43d5c6c767bef3978207968adfec8371899` |
| `results/lemon-v3/lemon-v3-mobilenetv3-small.onnx.data` | 6,118,688 | `b35a51f7112e0f80c5954881973dabed274122ac` |
| `results/multi-fruit-original-v1/best-model.pt` | 6,276,997 | `8c3545b0787415ab1f434ed6f70a4a84758b5060` |
| `results/multi-fruit-original-v1/multi-fruit-condition-mobilenetv3-small.onnx` | 6,154,849 | `56ac01a21934815b71ba3e7c24e1e206877d6e3f` |
| `results/multi-fruit-v1/model-output/best-model.pt` | 6,277,747 | `1a1f6950a2c6264bfdbd6fe50493c0c9490efddf` |
| `results/multi-fruit-v1/model-output/training-checkpoint.pt` | 24,960,835 | `c6bca0dfbf1fdb4d1b5600b33b3613165758130c` |
| `results/multicrop-plantvillage-v1/model-output/best-model.pt` | 6,360,563 | `88e7deb0d21f5bfd59a455bf596e29aa74fd1070` |
| `results/multicrop-plantvillage-v1/model-output/plantvillage-multicrop-mobilenetv3-small.onnx` | 6,236,849 | `e111c85adb42b1d9facec11d403067d877b723ff` |
| `results/multicrop-plantvillage-v1/model-output/training-checkpoint.pt` | 13,028,719 | `b52ba00df6c203c64dcf22b40c256071a5e9229b` |
| `results/multicrop-plantvillage-v2/model-output-refined/best-model.pt` | 6,360,563 | `d3bcf71bfe690b3d6d668cb32dcd674d66a22481` |
| `results/multicrop-plantvillage-v2/model-output-refined/plantvillage-full-multicrop-mobilenetv3-small-128.onnx` | 6,236,849 | `ad01f0e46d91dc79737c286ec53f17fb31d5e1b0` |
| `results/multicrop-plantvillage-v2/model-output-refined/plantvillage-full-multicrop-mobilenetv3-small.onnx` | 6,236,849 | `d2ce3c35fc2aaad23fe80ab8e9c7f34be7a8fdfb` |
| `results/multicrop-plantvillage-v2/model-output-refined/training-checkpoint.pt` | 20,575,277 | `d8b1e1afcbca678980e3590c4a95cc46db6568e4` |
| `results/multicrop-plantvillage-v2/model-output/best-model.pt` | 6,360,563 | `e4632fab3cfbf02ede6dd0567bc78fd4b9c6a511` |
| `results/multicrop-plantvillage-v2/model-output/training-checkpoint.pt` | 17,756,989 | `b8a070aab51738cc8a876db499b6271a95ba0a14` |
| `results/multicrop-plantvillage-v2/package/best-model.pt` | 6,360,563 | `d3bcf71bfe690b3d6d668cb32dcd674d66a22481` |
| `results/multicrop-plantvillage-v2/package/plantvillage-full-multicrop-mobilenetv3-small.onnx` | 6,236,849 | `d2ce3c35fc2aaad23fe80ab8e9c7f34be7a8fdfb` |
| `results/multicrop-plantvillage-v2/package/training-checkpoint.pt` | 20,575,277 | `d8b1e1afcbca678980e3590c4a95cc46db6568e4` |
| `results/ngld-mendeley-v5/best-model.pt` | 6,219,205 | `3b5d5e7e3c54ffdfd2c10f63a6947c9191425e87` |
| `results/ngld-mendeley-v5/ngld-mobilenetv3-small.onnx` | 6,097,449 | `f4032a2b00b2ec78b3a730f38133462da238508b` |
| `results/ngld-v5/model-output/best-model.pt` | 6,219,955 | `465f82c00898a09ecf20de331e444ec767e395ae` |
| `results/ngld-v5/model-output/training-checkpoint.pt` | 24,730,819 | `fa450a8d9a23f1902b3a436a4e7739bb3c237ced` |

**تنبيهات حزم ONNX:**
- ملفات `.onnx` مع `.onnx.data` حزمة واحدة عند اعتماد النموذج بصيغة external data. لا تنقل أو تحذف أحدهما منفرداً.
- النسخ embedded في Citrus/Lemon موجودة أيضاً؛ يجب توثيق أي نسخة هي المستخدمة فعلياً في التصدير/التطبيق.
- ظهور وزن داخل GitHub لا يثبت سلامته التشغيلية أو ملاءمته للتطبيق؛ يلزم تحقق العقد والوسوم وparity والتشغيل على Android.
- بعض الأوزان/الحزم مكررة تاريخياً في مسارات أرشيفية؛ لا تحذفها قبل مطابقة SHA-256 والتحقق من أن النسخة المرجعية قابلة للاسترجاع.

## 4. ما تدرب فعلياً وفق سجل التغطية

راجع `docs/TRAINING_COVERAGE-2026-11-25.md` وملفات النتائج الفردية قبل إعادة أي تشغيل.

| المجموعة/المهمة | حالة التدريب المسجلة | ما يجب فهمه |
|---|---|---|
| PlantVillage Full V2 | مدرّب — 54,304 صورة، 38 فئة | مجال مضبوط/مصدر واحد؛ ليس بيانات ساحلية سورية |
| Lemon V3 | مدرّب — 17,586 صورة، 18 فئة | تقسيم على مستوى الصورة؛ يحتاج حسم اختلاف المقاييس القديم/الجديد |
| Citrus Field V3 | مدرّب تاريخياً — 610 صور، 4 فئات؛ split audit **FAIL** | 5 أزواج pHash (1 cross-split/1 cross-label) و13 تعارض مجموعة أشجار؛ أعد التقسيم قبل الاعتماد |
| Grape Leaf Health Mendeley V1 | مدرّب — 2,574 صورة فريدة، 5 فئات؛ اختبار 61.17% / Macro-F1 55.08% | تقسيم pHash لا يثبت استقلال الكرمة/المزرعة؛ وسوم المجلدات غير مراجعة خبيرياً |
| مرشح grape continual fine-tuning | Validation فقط — Accuracy 70.63% / Macro-F1 65.32% | لم يُعد اختبار تاريخي مستقل للمرشح؛ ONNX parity ناجح، لكن لا اختبار Android أو ساحلي |
| Vitis Morphology V2 | تجربة قص ورقة/شكل على 100 صورة و59 مجموعة كرمة | تمييز أصناف مضبوطة؛ ليست تشخيص مرض، والأقنعة آلية غير ذهبية |
| NGLD V5 | مدرّب — 2,389 صورة، 4 فئات | تجميع pHash لا يثبت استقلال الكرمة/المزرعة؛ بحثي |
| GVLiD V5 Esca/Healthy | مدرّب — 1,323 صورة، فئتان | تقسيم بحسب الكرمات ضمن مصدر هندي واحد؛ يحتاج تكراراً مستقلاً |
| Multi-Fruit V1 | مدرّب — 2,308 صورة، 18 فئة | تصنيفات مختلطة غير متجانسة |
| PlantVillage subset V1 | مدرّب سابقاً — 2,660 صورة | خط أساس أقدم تجاوزه Full V2 |
| Vitis French morphology pilot | مدرّب — 127 من 504 صور، 14 صنفاً | مهمة شكل/صنف وليست مرضاً؛ 377 صورة لم تدخل ذلك الـpilot |
| Plasmopara V2 | تجربة مقاييس استكشافية — 280 صورة | لا أوزان موزعة؛ التحيز المصدر/EXIF والترخيص يحتاجان حسم |
| Citrus Zenodo V1 | لا تدريب معتمد | 1,944 ملفاً/1,863 بصمة فريدة؛ ترخيص إعادة الاستخدام ومصدر الصور غير محسومين |
| ESCA Mendeley V1 | تدريب تشخيصي صارم محجوب | 1,770 صورة؛ نوع الكاميرا مرتبط بالكامل بالفئة؛ توجد نتائج image-split وأصول تاريخية لا تصلح دليلاً على استقلال بيولوجي |
| FieldVitis V2 | محجوب | 555 صورة؛ ربط المصدر وهوية النبات/الموقع ومراجعة الوسوم غير مكتملة |
| GVLiD full 4-class | محجوب | تعارضات metadata/المجلدات وتكرارات عابرة للكروم؛ لا تقسيم بيولوجي صالح حالياً |
| Walnut | غير مدرّب | لا نموذج مخصص ولا مجموعة بيانات مؤهلة مثبتة |
| بيانات Morphology V2 / Algeria | بحث/بوابات جاهزية | لا تعتبر تدريباً تشخيصياً مكتملاً؛ راجع PR #48 المفتوح |

## 5. ما الذي لم يتدرب أو ما زال محجوباً؟

1. **الجوز:** لا نموذج ولا بيانات ميدانية مؤهلة مثبتة. يجب إنشاء مجموعة مستقلة تشمل الحالات الطبيعية الموسمية وتساقط الأوراق، لا وسمها كمرض تلقائياً.
2. **العنب الفرنسي — تشخيص الأمراض/الآفات:** لا يوجد حالياً نموذج تشخيصي مثبت على صور ساحلية سورية. نموذج المورفولوجيا الفرنسي منفصل عن تشخيص المرض.
3. **FieldVitis V2:** لا تدريب قبل ربط الصور بمصدرها/الكرمة/الموقع ومعالجة EXIF والوسوم.
4. **Citrus Zenodo V1:** لا تدريب قبل توضيح الترخيص ومصدر/مجموعة الصور.
5. **GVLiD 4-class:** لا تدريب قبل حل تعارضات metadata والتكرار واستعادة تقسيم مستقل.
6. **Morphology V2:** بوابات الهوية والوسوم والأقنعة والمراجعة ما زالت ضمن مسار بحث مفتوح؛ راجع PR #48.
7. **التحقق السوري:** لا يوجد حتى الآن اختبار خارجي مستقل موثق من مزارع الساحل السوري مع مراجعة خبير ومعايرة وامتناع.

## 6. أين توجد الأوزان؟

- الأوزان المسجلة على GitHub موجودة في المسارات المحددة في القسم 3، والنتائج التفصيلية في `results/` و`research/`.
- بعض سجلات Drive القديمة تذكر أرشيفات مثل Lemon وPlasmopara وNGLD وGVLiD وESCA وMulti-crop؛ هذه **إشارات تاريخية فقط**.
- لا توجد مطابقة حية في هذه اللقطة بين عناصر Drive وملفات GitHub؛ لذلك عمود Drive لكل وزن يظل **غير متحقق** حتى استعادة الوصول وجلب قائمة الملفات وحساب SHA-256 للنسخ المسترجعة.
- لا تفترض أن كل وزن موجود على GitHub له نسخة Drive، ولا أن كل اسم في سجل Drive التاريخي ما زال موجوداً.

## 7. النواقص التي تمنع إغلاق المهمة

- [ ] جرد Google Drive حياً: أسماء الملفات، IDs، المسارات، الأحجام الدقيقة، عدد عناصر الأرشيف.
- [ ] استرجاع النسخ المختلف عليها وحساب SHA-256 ومطابقة ملفات ONNX الخارجية.
- [ ] توحيد سجل كل تشغيل تدريب: run ID، commit الكود، dataset manifest، split manifest، config، metrics، artifacts، SHA-256، وموقع النسخة الاحتياطية.
- [ ] مراجعة الفروق بين `metrics.json` و`comparison.csv` وModel Cards، خصوصاً Lemon V3.
- [ ] جرد صور العنب الفرنسي غير المستخدمة وتحديد ما هو صالح للتدريب بعد بوابات الترخيص والهوية والوسوم.
- [ ] جرد بيانات الجوز وجمع صور ميدانية مستقلة.
- [ ] مراجعة كل فرع غير مدمج وطلبات السحب المفتوحة؛ حذف الفروع فقط بعد إثبات عدم وجود عمل فريد أو نسخة وحيدة.
- [ ] اختبار مرشحي النماذج على بيانات ساحلية سورية مستقلة، ومراجعة خبير ومعايرة/امتناع واختبار Android.
- [ ] ربط لوحة التحكم هذه تلقائياً أو إجرائياً بكل تحديث نموذج/أصل/تشغيل حتى لا تتقادم.

## 8. الفروع وطلبات السحب — تدقيق 29 تشرين الثاني 2026

أعاد التدقيق الحي جرد **61 فرعاً** حالياً شاملاً main. بعد دمج PR #53 وPR #54: 57 فرعاً متباعداً، فرع PR #55 ahead-only قبل الدمج، وفرعان خلف main، و`gh-pages` بلا سلف مشترك.
- **57 فرعاً متباعداً** في لقطة 2026-11-29؛ لا يعني ذلك أن كل فرع يحتوي ملفات فريدة.
- **فرعان متأخران فقط** بلا التزامات متقدمة: `integration/phase1-close-2026-11-27` (15 وراء main) و`training/multisymptom-multidisease-v1` (19 وراء main).
- `gh-pages` لا يملك سلفاً مشتركاً مع `main` ويحتوي 30 مسار نشر فريداً؛ manifest فيه يفعّل pilot بحثياً بثلاثة مسارات، بينما main معطل. لا يُحذف أو يُعطل تلقائياً.
- لم يُحذف أي فرع؛ أداة GitHub المتاحة لا تعرض عملية حذف ref/branch. لا تستخدم تحريك ref كبديل للحذف.

### طلبات السحب المفتوحة
- [PR #48](https://github.com/jonbander/dr-plant/pull/48): فرع Morphology V1/V2. رأس الفرع 93 التزاماً أمام main و35 خلفه. بعد دمج PR #53 وPR #54، مقارنة الشجرتين أظهرت 73 مساراً خاصاً بالفرع، و35 مساراً مختلف المحتوى، و148 مساراً موجوداً في main وغير موجود في الفرع؛ لم تعد هناك أصول ثنائية فريدة في الفرع بعد PR #54؛ تم نقل embeddings بصيغة NPZ وصورة contact sheet إلى main. المتبقي من 73 مساراً فريداً هو مستندات/برامج/بوابات بحثية، لا أوزان فريدة. لا توجد check-runs مسجلة لرأس PR، وحالة الدمج غير جاهزة؛ لا تدمجه كاملاً دون إعادة تأسيس ومراجعة.
- [PR #50](https://github.com/jonbander/dr-plant/pull/50): **مغلق** بعد نقل التحديثات الآمنة عبر PR #53؛ الفرع لا يملك مسارات فريدة، وبقيت فيه 15 نسخة أقدم/مختلفة. لا تعِد فتحه أو دمجه.
- يجري إعداد فرع مصالحة نظيف من main لإدخال التحديثات الآمنة فقط، مع الحفاظ على كل السجلات الأحدث ومنع تكرار Plasmopara.

لا يُحذف فرع لمجرد أنه متأخر أو متباعد. يجب فحص الملفات الفريدة وطلبات السحب والأصول قبل أي حذف. راجع `docs/BRANCH_AUDIT_AR-2026-11-29.md` للتفاصيل.
## 9. المراجع التي يجب فتحها بعد هذه الصفحة

- مركز التحكم: `docs/PROJECT_CONTROL_CENTER_AR.md`
- سجل النماذج التفصيلي: `docs/RESEARCH_MODEL_REGISTRY_AR.md`
- السجل المنظم: `data/model-evidence-registry.json`
- تغطية التدريب: `docs/TRAINING_COVERAGE-2026-11-25.md`
- فهرس مواقع الأصول: `docs/ASSET_LOCATION_REGISTER_AR-2026-11-29.md`
- سجل Drive التاريخي: `docs/DRIVE_BACKUP_REGISTER.md`
- تدقيق الفروع وطلبات السحب: `docs/BRANCH_AUDIT_AR-2026-11-29.md`
- موجّه النماذج: `docs/MODEL_ROUTER_INTEGRATION_AR.md`
- حالة الإنتاج: `public/models/plant-disease/manifest.json`

---
**حالة الوثيقة:** جرد GitHub مفصل وفق لقطة main؛ ليست شهادة مطابقة Drive أو تحقق SHA-256 تشفيري. يجب تحديثها عند كل تدريب أو نقل أو تغيير حالة نموذج.


## 10. تعارض main مقابل gh-pages — قرار نشر مطلوب

- `main`: النموذج الإنتاجي placeholder ومعطّل (`enabled:false`)، وملف التسميات الإنتاجي فارغ؛ مسارات model router البحثية لا تملك runtime paths أو mapping متحققاً.
- `gh-pages`: حزمة PWA بتاريخ 2026-11-24، manifest فيها `enabled:true` و3 routes مفعّلة (French grape / Moroccan citrus / tomato) بوضع `candidate + pilotMode`. كود الحزمة يسمح باشتباه بصري تجريبي عند اجتياز عتباتها، ولا يقدم تشخيصاً مؤكداً. README يقر بعدم وجود تحقق سوري وبأن الدرجات raw.
- مسار العنب لا يمثل تدريباً على صنف العنب الفرنسي تحديداً، ومسار الحمضيات مبني على بستان مغربي. لا تعرضهما كتحقق محلي.
- لم يتم تعديل gh-pages؛ تعطيله يغير سلوك التطبيق المنشور ويحتاج قراراً صريحاً. حالة خدمة Pages الحية لم تُتحقق بشكل مستقل.


تنبيه قبول Citrus Field V3: تدقيق pHash وتقسيم الأشجار فشلا؛ أرقام الاختبار التاريخية ليست دليلاً مستقلاً خالياً من التسرب.


### مرشحو حذف الفروع بعد الدمج

أقوى المرشحين: `docs/master-inventory-2026-11-29` (شجرة مطابقة تماماً لـmain)، `integration/phase1-close-2026-11-27` (15 خلفاً، بلا مسارات فريدة)، `training/multisymptom-multidisease-v1` (19 خلفاً، بلا مسارات فريدة)، ومرجعا `research/source-of-truth` و`research/three-crop-v1-scope` بعد PR #51. لم يتم حذفها لأن أداة حذف الفروع غير متاحة.


## Vitis Morphology V2 artifacts imported — 29 November 2026

- Source: Dryad CC0-1.0, 504 controlled images from 272 vine-position groups; French-origin cultivar subset, captured at a California light-box repository, not Syrian field photos.
- V2 paired experiment: 100 images, 59 vine groups, 14 cultivars, 3 grouped folds. Full-image CNN Macro-F1 59.43%; leaf-crop CNN 64.98% (+5.55); leaf-crop + geometric features 65.10% (+0.12 only); shape-only 20.58%.
- This is cultivar/morphology research, not disease diagnosis. No model weights were produced in V2; embeddings and feature tables are research artifacts. Gold masks reviewed: zero.
- Assets: `results/vitis-morphology-v2-2026-11-27/` and `results/vitis-morphology-gold-masks-2026-11-27/` (README/template/sample manifest only; large embedded review.html could not be transferred and no empty placeholder was retained).
- Algeria reference candidate: 477 images, eight varieties, CC BY 4.0 declared; sample audit shows graph-paper backgrounds, not field photos. Companion masks are pseudo-labels, not gold. No disease labels and no training performed.
- Raw Vitis (2.32 GB) and Algeria (1.6 GB) archives are not in GitHub. Historical Drive backup statements have not been reverified in this session.


## عدد السجلات المركزي بعد PR #54

فرع المصالحة المقترح يضم **27 مجموعة بيانات** و**16 نموذجاً/تجربة**. أضيفت ثلاثة سجلات مستقلة لمصادر morphology الجزائرية (صور ALGERIA، أرشيف FINAL_MASKS متعدد المصادر، وDETECT LEAVES pseudo-masks) مع بقاءها reference-only؛ كما أضيفت نتائج Vitis Morphology V2 إلى سجل Dryad القائم دون اعتبارها نموذج مرض.


**الحالة بعد PR #54:** 27 مجموعة بيانات/مورد و16 سجل نموذج/تجربة على main. PR #53 و#54 مدمجان، PR #50 مغلق، وPR #48 هو طلب السحب المفتوح الوحيد.


**PR #55:** تحديث توثيقي فقط لتثبيت حالة الفروع بعد دمج PR #53 و#54 وإغلاق PR #50؛ لا يغير الكود أو الأوزان.


### Legacy research harness outside GitHub

A 13,231-byte `DrPlant-trained-model-test.html` dated 2026-11-26 exists in ChatGPT Library only; it is not in main or verified in Drive. It pins commit `79839b87...`, exposes three research models, and has no reliable OOD rejection. Do not treat it as the canonical app or copy it unchanged. Its Citrus Field V3 score is now subject to the split-integrity failure recorded in main.

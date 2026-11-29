# تحديث أدلة حلم إيرينيوم العنب — 29 تشرين الثاني 2026

## القرار

إضافة مرجع مورفولوجي محدد لآفة **Colomerus vitis** إلى قاعدة أدلة Dr.Plant، وتحسين فرز الأعراض اليدوي بحيث يميز النمط المزدوج (بثور الوجه العلوي + النسيج اللبادي المتضخم أسفل الورقة). الحالة تبقى `reference_only`؛ لا توجد هنا مصادقة على وجود الآفة أو انتشارها في الساحل السوري.

## ما يصفه مرجع INRAE

- بثور صغيرة متفاوتة الحجم على الوجه العلوي لنصل الورقة، مع تشوه النصل.
- في الوجه السفلي المقابل، تضخم شعيرات البشرة مكوّناً زغباً/نسيجاً لبادياً أبيض، قد يتحول لاحقاً إلى وردي أو أحمر أو بني.
- قد تظهر مناطق الشعر المتضخم أيضاً على أعناق الأوراق والمحاليق والبراعم الزهرية.
- في الإصابات الشديدة قد تتبثر مساحة واسعة من الورقة، وقد تسقط الأوراق شديدة الإصابة.
- يذكر المرجع أن العلاقة بين شدة ضرر الأوراق والخسائر الكمية أو النوعية عند الحصاد محل نقاش؛ لذلك لا نضيف تقديراً للخسارة أو الإنتاجية.
- يصف مرجع دورة الحياة توقيتاً مرتبطاً بانتفاخ البراعم ومراحل نمو الكرمة في فرنسا. لا يجوز نقل تواريخه أو عدد أجياله إلى الساحل السوري دون رصد محلي.

## أثر ذلك على التطبيق

- أضيف خيار أعراض مستقل: `erineum_pair`، يطلب من المستخدم ملاحظة العلامتين على وجهي الورقة.
- يطابق هذا النمط سجل حلم تبثر العنب فقط عند اختيار أوراق العنب الفرنسي؛ لا يطابق الحمضيات أو الزيتون أو أجزاء النبات الأخرى.
- يبقى الناتج فرزاً أولياً/مرجعاً محتملاً، وليس تشخيصاً مؤكداً. فحص مكبر أو مراجعة مختص لازمان عند الحاجة لتأكيد هوية الأكاروس.
- صُححت بطاقة الآفة في التطبيق: أزيل ادعاء «شائعة جداً في الساحل السوري» وتوقيت «نيسان» والتدخل الوقائي غير المسند. لا توجد توصية مبيد أو جرعة.

## مراجع موثوقة

1. INRAE ePhytia — [Damage and nuisance](https://ephytia.inrae.fr/en/C/7031/Grapevine-Damage-and-nuisance)
2. INRAE ePhytia — [Description of the mite](https://ephytia.inrae.fr/en/C/7033/Grapevine-Description-of-the-mite)
3. INRAE ePhytia — [Life cycle and population dynamics](https://ephytia.inrae.fr/en/C/7032/Grapevine-Life-cycle-population-dynamics)
4. Guedes et al. (2024) — [Alterations induced by Colomerus vitis on the structural and physiological leaf features of two grape cultivars](https://doi.org/10.1007/s10493-023-00884-2)

### صور مرجعية في INRAE

هذه روابط لمعاينات المصدر الأصلي فقط؛ لم تُنزّل الصور ولم تُضف إلى التدريب أو المستودع. حقوق إعادة الاستخدام لم تُحسم، لذلك لا يجوز نسخها أو إعادة توزيعها قبل مراجعة الترخيص:

- [Figure 1 — Erinose12](https://ephytia.inrae.fr/en/I/39559/Erinose12)
- [Figure 2 — Erinose11](https://ephytia.inrae.fr/en/I/39558/Erinose11)
- [Figure 3 — Erinose15](https://ephytia.inrae.fr/en/I/39562/Erinose15)
- [Figure 4 — Erinose13](https://ephytia.inrae.fr/en/I/39560/Erinose13)
- [Figure 5 — Erinose14](https://ephytia.inrae.fr/en/I/39561/Erinose14)
- [Figure 6 — Erinose17](https://ephytia.inrae.fr/en/I/39564/Erinose17)
- [Figure 7 — Erinose6](https://ephytia.inrae.fr/en/I/10780/Erinose6)
- [Figure 8 — Erinose8](https://ephytia.inrae.fr/en/I/28540/Erinose8)
- [Figure 9 — Erinose9](https://ephytia.inrae.fr/en/I/28541/Erinose9)

## ما لم يتغير

- لم تُعدّل أي أوزان أو ملفات ONNX أو نتائج تدريب.
- لم تُضف أي صورة إلى بيانات التدريب.
- لم يُرفع مستوى الدليل إلى `reported` أو `expert_confirmed`.
- لم تتغير إعدادات الإنتاج أو تفعيل النماذج.
- لم يبدأ تدريب جديد؛ بوابة التدريب Phase 0 ما زالت NO-GO وفق مراجعة 2026-11-29.

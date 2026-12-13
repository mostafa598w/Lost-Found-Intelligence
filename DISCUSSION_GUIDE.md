# دليل المناقشة — Lost & Found Intelligence

## شرح المصطلحات ببساطة

- **Knowledge Representation:** طريقة منظمة نمثل بيها معلومات المجال وعلاقاتها عشان الكمبيوتر يقدر يستنتج معلومات جديدة.
- **Ontology:** وصف رسمي لمفاهيم المجال والعلاقات والقواعد بينها. هنا بنوصف الأغراض والبلاغات والأماكن.
- **OWL:** لغة مبنية على Description Logic لكتابة ontology مفهومة للـ reasoner.
- **Class:** مجموعة أفراد لهم نوع مشترك، زي `ElectronicItem`.
- **Individual:** عنصر محدد من الـ class، زي `Phone1`.
- **Object Property:** علاقة بين فردين، زي `hasCategory` بين Item و ItemCategory.
- **Data Property:** علاقة بين فرد وقيمة بيانات، زي `itemColor` وقيمتها النصية Blue.
- **Axiom:** قاعدة أو حقيقة مكتوبة في ontology.
- **Reasoner:** برنامج زي Pellet يفحص axioms ويستنتج membership أو علاقات لازمة من الحقائق.
- **Logical Inference:** نتيجة منطقية مفروضة من axioms والحقائق، مش تخمين تشابه.
- **Reasoning vs Similarity Matching:** Pellet يقدر يستنتج إن العنصر MobilePhone بسبب category. Python يقارن وصفين ويطلع score مرجح. الدرجة لا تثبت الملكية.

## أسئلة متوقعة وإجاباتها

1. **إيه المشكلة اللي المشروع بيحلها؟** بيربط بلاغات الفقد والعثور وبيساعد المستخدم يراجع مرشحين مناسبين.
2. **ليه استخدمنا ontology؟** عشان المفاهيم والعلاقات تبقى رسمية وقابلة للاستدلال وإعادة الاستخدام.
3. **إيه الفرق بين class و individual؟** `MobilePhone` نوع؛ `Phone1` فرد معين.
4. **إيه دور OWL؟** تمثيل classes وproperties وقيود منطقية يفهمها reasoner.
5. **إيه معنى equivalent class؟** تعريف لازم وكافي؛ لو شروطه اتحققت للفرد، reasoner يصنفه تلقائياً.
6. **إزاي الموبايل بيتصنف؟** `Item` له `hasCategory MobilePhoneCategory`، ومنه Pellet يستنتج `MobilePhone` ثم `ElectronicItem`.
7. **إيه فايدة Pellet؟** ينفذ استدلال Description Logic على axioms الحقيقية.
8. **هل score المطابقة استدلال OWL؟** لأ؛ ده ترتيب Python مستقل، والواجهة بتفصله عن استنتاجات Pellet.
9. **هل score عالي يثبت الملكية؟** لأ، هو مرشح للمراجعة فقط.
10. **إيه البيانات اللي بتدخل score؟** category وcolor وbrand وlocation وdescription وdate بأوزان ظاهرة.
11. **ليه SQLite؟** بسيطة ومحلية ومناسبة للعرض الأكاديمي، والجداول تحفظ البلاغات والادعاءات.
12. **إزاي بنمنع اعتماد claims آلياً؟** القرار محصور في إجراء إدارة محمي بكلمة سر إعداد.
13. **ماذا يحدث لو غيرنا category؟** بعد إعادة Pellet، يتغير class المستنتج؛ الفئات المعرّفة لها قيود كافية منفصلة.
14. **ما حدود النشر على Streamlit Cloud؟** SQLite على القرص المحلي مش تخزين دائم مضمون؛ الإنتاج يحتاج قاعدة بيانات مدارة.
15. **إزاي أفتح ontology؟** Protégé → Open → اختار `ontology/LostAndFound.owl` ثم اختار Pellet plugin أو HermiT من Reasoner.

## سيناريو عرض كامل

1. أدخل facts: Item `item_1`، و`hasCategory MobilePhoneCategory`، و`itemColor Blue`، وبلاغ Lost مرتبط به.
2. الـ axioms: `MobilePhone ≡ Item and hasCategory value MobilePhoneCategory`، و`MobilePhone ⊑ ElectronicItem ⊑ Item`.
3. شغّل Pellet من التطبيق أو Protégé.
4. النتيجة: Pellet يستنتج `MobilePhone` و`ElectronicItem` و`Item`. دي inferred types فعلية من ontology.
5. أدخل بلاغ Found لموبايل أزرق؛ Python يحسب الأوزان ويعرض النتيجة والاختلافات، والـ reasoner يعرض التصنيفات المشتركة منفصلين.
6. غيّر حقيقة category في نسخة تجربة إلى `WalletCategory` وشغّل Pellet مجدداً؛ يصبح التصنيف `Wallet` و`PersonalBelonging` ولا يظهر `MobilePhone`.
7. ناقش إن حتى تطابق الوصف واللون لا يثبت ملكية الجهاز؛ لازم مطالبة ومراجعة بشرية.

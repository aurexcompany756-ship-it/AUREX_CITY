# تقرير التحقق — LTA 0.4.6

- اختبار مرجعي مستقل لمعادلات انتقال الحمل: 17/17 ناجح.
- فحص بنيوي لأقواس وكتل ملفات C#: 62/62 ملفًا.
- قائمة Unity Editor تحتوي على 205 تأكيدات معرفة في المصدر، لم تُشغّل في هذه البيئة.
- لم يتم تشغيل Unity compilation أو Play Mode أو Android APK build أو اختبار هاتف حقيقي.

## بوابة الاعتماد التالية
1. افتح المشروع في Unity 6000.7.0f1.
2. شغّل AUREX > Diagnostics > Run Core Systems Self-Test.
3. جرّب تسارعًا مستقيمًا وفرملة قوية ومنحنيات يمين ويسار على مضمار الاختبار.
4. عاير wheelbaseMetres وtrackWidthMetres وcentreOfGravityHeightMetres وfrontStaticWeightBias لكل فئة مركبة من أبعاد مجسمها الفعلية.
5. أنشئ APK Development واختبره على هاتف Android فعلي.

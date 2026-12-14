# شاشة البداية وإعدادات الجهاز — LTA 0.4.17

## Runtime wiring
AurexRuntimeEntry ينشئ خدمات العالم واللاعب والحفظ والـHUD وAurexPlaySessionController أولًا، ثم ينشئ AurexFirstRunController ويمرر إليه اللاعب والحفظ والجلسة والإيقاف والأداء والـStreaming. بذلك أصبحت الواجهة جزءًا من مسار بدء التشغيل.

## Front-end state
- التقاط Position وFacingRotation كنقطة الميناء الافتراضية.
- تعطيل حركة اللاعب ومدخل المركبة، وتصفيير مدخلات اللمس.
- SetInputSuppressed(true) يخفي HUD والهاتف والكاميرا واللمس.
- SetFrontEndOpen(true) يحجب pause shortcuts وautosave حتى الدخول.
- SetPaused(true, false) يوقف الزمن والصوت دون إنشاء ملف حفظ جديد لمجرد فتح القائمة.

## Continue / Start
Continue يعمل عند وجود lta_profile_v1.json أو نسخة .bak. استدعاء Load يسبق فك القفل؛ إذا فشل يبقى اللاعب في القائمة. Start Harbour يستدعي TeleportTo لنقطة البداية ولا يحذف الملف أو المحفظة.

## Settings
AurexPerformanceGovernor يقرأ تفضيل PlayerPrefs، وإلا يوصي بفئة من RAM وGPU memory وعدد الأنوية. تطبيق الاختيار يحدّث QualitySettings ويحفظ التفضيل. سقوف Android المطلوبة هي 30/45/60 FPS وليست قياسًا فعليًا. AurexWorldStreamingDirector يحدث ميزانية الخلايا ويجددها عند تغيير الفئة. كثافة NPC/traffic الإقليمية يعاد حسابها عند التشغيل التالي.

منظور الكاميرا وحساسيتها محفوظان عبر PlayerPrefs، والحساسية مشتركة بين الماوس واللمس. الصوت الرئيسي محفوظ كـAudioListener.volume، ويتم Flush عند الانتقال للخلفية أو الإغلاق.

## UI isolation
أثناء القائمة تُحجب واجهات الهاتف، الإيقاف، الاستكشاف، الحفظ، LAN، الأحداث، المتجر، الورشة، محطة الوقود والمهمات. دليل التحكم يستخدم ScrollView رأسيًا مع زر رجوع ثابت خارج مساحة التمرير.

## حدود الاختبار
59 اختبار Python خاص بهذه الدفعة، بالإضافة إلى 242 اختبارًا من الإصدارات السابقة. 193 تأكيد Unity Editor موجودة لكنها لم تُشغّل. يلزم Unity Compile وPlay Mode واختبار المقاسات واللمس وبناء APK.

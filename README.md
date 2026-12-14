# LTA — Legends Through Adventures

Android-first open-world game project. Windows PC is the secondary target.

## Product and technology direction
- **Game:** LTA — Legends Through Adventures
- **Engine:** AUREX Engine
- **Primary platform:** Android
- **Secondary platform:** Windows PC
- **Runtime:** Unity 6.x; actual Editor compilation remains a required acceptance gate.

## Latest release record: 0.4.17
**First Run Menu & Android Adaptive Settings**

- [Release notes](LTA_0.4.17/README_AR.md)
- [Changelog](LTA_0.4.17/CHANGELOG_0.4.17_AR.md)
- [Release manifest](LTA_0.4.17/RELEASE_MANIFEST_0.4.17.json)
- [Validation report](LTA_0.4.17/RELEASE_VALIDATION_AR.md)
- [First-run controller source](LTA_0.4.17/Source/AurexFirstRunController.cs)
- [59 first-run contract tests](LTA_0.4.17/Tests/test_first_run_menu_0417.py)
- [Front-end technical note](LTA_0.4.17/Docs/40_FIRST_RUN_FRONT_END_AND_ANDROID_SETTINGS_0.4.17_AR.md)
- [GitHub sync limitations](LTA_0.4.17/REPOSITORY_SYNC_STATUS_AR.md)

## Important repository completeness note
This repository includes release metadata, the new first-run controller source, its test suite, and documentation for 0.4.17. It does **not yet** include every modified Unity source file from the full release or the full binary release ZIP. Use the separate verified 0.4.17 ZIP as the complete source distribution; do not treat this GitHub tree alone as a complete Unity checkout.

## Verification limits
The 301 Python tests and static C# checks are reference/source checks. Unity Editor assertions have not been executed; Unity compilation, Play Mode, Android APK build, and real-device testing remain outstanding. Android frame-rate values in the settings are requested caps, not measured FPS.

## Project safeguards
1. Preserve the original WebGL2 source.
2. Never delete parent release files by default.
3. Keep verified snapshots and SHA-256 records.
4. Do not mark an untested feature as a tested build.

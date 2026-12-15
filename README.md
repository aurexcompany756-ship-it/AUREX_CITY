# LTA — Legends Through Adventures

Android-first open-world game project. Windows PC is the secondary target.

## Product and technology direction
- **Game:** LTA — Legends Through Adventures
- **Engine:** AUREX Engine
- **Primary platform:** Android
- **Secondary platform:** Windows PC
- **Runtime:** Unity 6.x; actual Editor compilation remains a required acceptance gate.

## Latest Unity release record: 0.4.17
**First Run Menu & Android Adaptive Settings**

- [Release notes](LTA_0.4.17/README_AR.md)
- [Changelog](LTA_0.4.17/CHANGELOG_0.4.17_AR.md)
- [Release manifest](LTA_0.4.17/RELEASE_MANIFEST_0.4.17.json)
- [Validation report](LTA_0.4.17/RELEASE_VALIDATION_AR.md)
- [First-run controller source](LTA_0.4.17/Source/AurexFirstRunController.cs)
- [59 first-run contract tests](LTA_0.4.17/Tests/test_first_run_menu_0417.py)
- [Front-end technical note](LTA_0.4.17/Docs/40_FIRST_RUN_FRONT_END_AND_ANDROID_SETTINGS_0.4.17_AR.md)
- [GitHub sync limitations](LTA_0.4.17/REPOSITORY_SYNC_STATUS_AR.md)

## Additional runtime track: custom WebGL2 LTA 0.5.10

The repository now also contains an **additional TypeScript + custom WebGL 2 + PWA runtime track** for Legends Through Adventures, version 0.5.10: [open the WebGL2 0.5.10 release directory](WEBGL2_0.5.10/README.md). This is separate from the Unity 6.x 0.4.17 history above; it does not replace or claim to be a Unity project.

The additive WebGL2 folder contains ordered per-file source patches from its 0.5.9 baseline, new regression tests, release notes, manifest and verification report. The complete cumulative WebGL2 source/build distribution is delivered separately as a verified ZIP; the ZIP is not committed in this repository tree, and this release is **not** a native Android APK.

## Important repository completeness note
This repository includes release metadata, the new first-run controller source, its test suite, and documentation for the Unity 0.4.17 line. It does **not yet** include every modified Unity source file from the full release or the full binary release ZIP. Use the separate verified 0.4.17 ZIP as the complete source distribution; do not treat this GitHub tree alone as a complete Unity checkout. Similarly, the WebGL2 directory is a focused source-delta mirror, not the complete cumulative archive.

## Verification limits
The 301 Python tests and static C# checks are reference/source checks. Unity Editor assertions have not been executed; Unity compilation, Play Mode, Android APK build, and real-device testing remain outstanding. Android frame-rate values in the settings are requested caps, not measured FPS. The WebGL2 0.5.10 Node tests do not replace Chromium/WebGL visual acceptance or physical Android device profiling.

## Project safeguards
1. Preserve both Unity and WebGL2 source histories.
2. Never delete parent release files by default.
3. Keep verified snapshots and SHA-256 records.
4. Do not mark an untested feature as a tested build.

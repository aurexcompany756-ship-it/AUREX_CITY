# LTA — Legends Through Adventures

Android-first open-world game project.

## Product and technology direction
- **Game:** LTA — Legends Through Adventures
- **Company:** AUREX
- **Reusable engine:** AUREX Engine
- **Primary platform:** Android
- **Unity line:** Unity 6.x work remains under `LTA_0.4.17/` and its historical release records.
- **Additional runtime line:** custom TypeScript + WebGL 2 + PWA work is maintained separately under `WEBGL2_0.5.10/`.

## Latest Unity release record: 0.4.17
**First Run Menu & Android Adaptive Settings**

- [Release notes](LTA_0.4.17/README_AR.md)
- [Changelog](LTA_0.4.17/CHANGELOG_0.4.17_AR.md)
- [Release manifest](LTA_0.4.17/RELEASE_MANIFEST_0.4.17.json)
- [Validation report](LTA_0.4.17/RELEASE_VALIDATION_AR.md)
- [First-run controller source](LTA_0.4.17/Source/AurexFirstRunController.cs)
- [59 first-run contract tests](LTA_0.4.17/Tests/test_first_run_menu_0417.py)
- [Front-end technical note](LTA_0.4.17/Docs/40_FIRST_RUN_FRONT_END_AND_ANDROID_SETTINGS_0.4.17_AR.md)

## Additional runtime track: custom WebGL2 LTA 0.5.10

The repository also documents the separate **TypeScript + custom WebGL 2 + PWA runtime track** for LTA 0.5.10: [open the WebGL2 release directory](WEBGL2_0.5.10/README.md). This is not a Unity project and does not replace the Unity history.

The GitHub WebGL2 folder contains release notes, manifest, test report and focused regression tests. The complete cumulative WebGL2 source/build distribution is delivered separately as a verified ZIP. The ZIP is not committed in this repository tree, and this release is **not** a native Android APK.

## Repository completeness
The Unity 0.4.17 folder contains release metadata, the new first-run controller source, tests and docs, but not every modified Unity source file or the full release ZIP. The WebGL2 0.5.10 folder is likewise a documentation/test mirror, not the complete cumulative source tree. Use the corresponding verified release archives for complete source distributions.

## Verification limits
Unity Editor assertions have not been executed; Unity compilation, Play Mode, Android APK build and real-device testing remain outstanding. The WebGL2 Node tests do not replace Chromium/WebGL visual acceptance or physical Android device profiling.

## Project safeguards
1. Preserve both Unity and WebGL2 histories as separate runtime lines.
2. Never delete parent release files by default.
3. Keep verified snapshots and SHA-256 records.
4. Do not mark an untested feature as a tested build.

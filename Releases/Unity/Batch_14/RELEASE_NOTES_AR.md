# LTA Unity Batch 14 — First Session Reliability

Date: 2026-12-15
Parent: Batch 13
Unity: 6000.7.0f1
Platforms: Android first, Windows second

## Batch changes
- Title screen distinguishes a saved journey from a new journey and exposes the save/backup status.
- Pause menu adds a touch-accessible LOAD LAST SAVED JOURNEY action.
- Runtime readiness performs a temporary write/read/delete probe in Application.persistentDataPath without modifying the real player profile.
- Save schema remains version 5; no source files are deleted.

## Verification
- Python source-contract tests: 227/227 PASS.
- C# lexical scan: 73 files, zero delimiter/preprocessor issues.
- JSON/asmdef parse: 6/6 PASS.
- Clean patch application from Batch 13 reproduced the Batch 14 project byte-for-byte.

## Not verified
No Unity Editor compilation, Play Mode, Android APK build, or physical Android testing was performed. These checks are still required before calling this a playable APK.

## Full handoff
The project ZIP and full handoff ZIP are delivered in the ChatGPT conversation. This GitHub release branch stores the Batch 14 release notes, restore metadata, and source patch once it is committed.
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

## GitHub source preservation
- The compressed source delta is stored in this folder as BATCH_14_SOURCE_DELTA.patch.gz.
- Its SHA-256 is recorded in BATCH_14_SOURCE_DELTA.patch.gz.sha256 and BATCH_14_RESTORE_POINT.json.
- The branch is based on Batch 13 branch unity-lta-batch13-first-playable.

## Not verified
No Unity Editor compilation, Play Mode, Android APK build, or physical Android testing was performed. These checks are still required before calling this a playable APK.

## Full handoff
The self-contained project ZIP and full handoff ZIP are attached to the ChatGPT delivery. The GitHub branch stores the complete Batch 14 source delta so it can be applied on top of its Batch 13 parent.
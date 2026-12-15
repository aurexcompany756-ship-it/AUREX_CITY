# LTA Unity — Batch 13 source update

Date: 2026-12-15
Game: LTA — Legends Through Adventures
Engine: AUREX Engine
Unity target: 6000.7.0f1
Priority: Android first, then Windows

## What is included in this GitHub release
- `BATCH_13_SOURCE_DELTA.patch.gz`: the compressed unified source/documentation patch for Batch 13.
- The patch contains the new one-command Unity Editor quick-start, stronger first-playable runtime readiness checks, the related tests, Arabic/English release notes, and the updated first-run instructions.
- It preserves the Batch 12 source as its parent; the patch does not replace the WebGL2 line and does not delete project files.

## Source lineage and verification
- Parent Unity archive: `LTA_Unity_Project_Development_Batch_12.zip`
- Parent SHA-256: `7537a21e3f93cf5a1d3f62b6f9384af89638aa1ba6502c4d30a94d13f4b999c1`
- Batch 13 project archive SHA-256 (local handoff artifact, not stored as a GitHub binary in this commit): `16c0b048c0626ba2a7ee60907b3dede346365be7956aff961cc07988b477fd2e`
- Batch 13 full handoff SHA-256 (local handoff artifact, not stored as a GitHub binary in this commit): `3021dedc8ec23c0461e3e605c05de91239b439d651577ecbd130ebb6621c5c09`
- Compressed patch SHA-256: `1ef683d6fbce116bef7ad4f2a2ec107becb5c38a63287c86730336eec587220b`
- Uncompressed patch SHA-256: `b7f0ab7ff23a784f8c7de362435cbee1a00fafa1af6bd10b5611e68e80873298`
- Source delta: 154 unchanged, 4 modified, 9 added, 0 deleted.
- Python source-contract suite: 219/219 passed; clean extraction and manifest hashes passed.

## How to apply
1. Extract the exact Batch 12 parent archive listed above.
2. Download `BATCH_13_SOURCE_DELTA.patch.gz` from this folder and decompress it to `BATCH_13_SOURCE_DELTA.patch`.
3. From the extracted `LTA_Unity_Project` root, apply with `patch -p1 < BATCH_13_SOURCE_DELTA.patch`.
4. Open with Unity `6000.7.0f1`, resolve packages, compile, then run the first-playable checks.

## Important limits
The 336,594-byte Batch 13 Unity ZIP and the 626,986-byte full handoff ZIP were generated and verified locally and are linked in the ChatGPT delivery, but the binary ZIPs are not stored in this Git commit. This branch stores the actual source delta so the code update is preserved in GitHub. Unity C# compilation, Play Mode, Android APK build, and physical-device testing were not run in this environment. The 219 Python checks are source-contract tests, not Unity runtime verification.

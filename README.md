# LTA — Legends Through Adventures

Android-first open-world game project. Windows PC is the secondary target.

## Product and technology direction

- **Game:** LTA — Legends Through Adventures
- **Engine layer:** AUREX Engine
- **Runtime foundation:** Unity 6.x (Unity compilation and build still require local verification)
- **Primary platform:** Android
- **Secondary platform:** Windows PC
- **Legacy source:** WebGL2 project; preserve its original source and migrate useful assets, specifications, algorithms, and tests selectively.

## Current release record

The latest release record in this repository is **LTA 0.4.16 — Playable Core Integration**.

- Release notes: [LTA_0.4.16/README_AR.md](LTA_0.4.16/README_AR.md)
- Changelog: [LTA_0.4.16/CHANGELOG_0.4.16_AR.md](LTA_0.4.16/CHANGELOG_0.4.16_AR.md)
- Manifest: [LTA_0.4.16/RELEASE_MANIFEST_0.4.16.json](LTA_0.4.16/RELEASE_MANIFEST_0.4.16.json)
- Validation: [LTA_0.4.16/RELEASE_VALIDATION_AR.md](LTA_0.4.16/RELEASE_VALIDATION_AR.md)
- Source patch and application instructions: [LTA_0.4.16/Patches](LTA_0.4.16/Patches)
- Main session controller source: [AurexPlaySessionController.cs](LTA_0.4.16/Source/AurexPlaySessionController.cs)
- Playable-session tests: [test_playable_session_0416.py](LTA_0.4.16/Tests/test_playable_session_0416.py)

## Repository completeness limitation

This repository contains release metadata and cumulative source patches for recent releases, including the full source delta for 0.4.16. **It does not yet contain a complete checkout of every Unity project file or the full binary release ZIP.** Apply the 0.4.15-to-0.4.16 patch on top of the corresponding 0.4.15 source archive, or use the separate verified full-release ZIP. Do not treat the patch-only Git tree as a self-contained Unity project.

## Preparation documents

- docs/PROJECT_CHARTER.md — scope, priorities, and non-goals
- docs/UNITY_ARCHITECTURE.md — proposed project structure and system boundaries
- docs/MIGRATION_PLAN.md — safe WebGL2-to-Unity migration procedure
- docs/ANDROID_PERFORMANCE.md — Android-first performance strategy
- docs/QUALITY_GATES.md — test and release acceptance criteria

## Safety rules

1. Never overwrite or delete the original WebGL2 source.
2. Keep a verified backup before migration.
3. Migrate assets directly only when formats and licenses permit.
4. Reimplement browser-specific JavaScript/WebGL runtime systems in Unity C# where needed.
5. Mark a feature complete only after a reproducible test.
6. Do not claim an APK, Windows build, or playable feature exists until it has actually been built and tested.

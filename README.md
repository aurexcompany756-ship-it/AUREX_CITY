# LTA — Legends Through Adventures

Android-first open-world game project. Windows PC is the secondary target.

## Product and technology direction

- **Game:** LTA — Legends Through Adventures
- **Engine layer:** AUREX Engine
- **Runtime foundation:** Unity 6.3 LTS (Unity compilation and build still require local verification)
- **Primary platform:** Android
- **Secondary platform:** Windows PC
- **Legacy source:** WebGL2 project; preserve its original source and migrate useful assets, specifications, algorithms, and tests selectively.

## Current release record

The latest release record in this repository is **LTA 0.4.15 — Persistent Wallet & Session Continuity**.

- Release notes: [LTA_0.4.15/README_AR.md](LTA_0.4.15/README_AR.md)
- Changelog: [LTA_0.4.15/CHANGELOG_0.4.15_AR.md](LTA_0.4.15/CHANGELOG_0.4.15_AR.md)
- Manifest: [LTA_0.4.15/RELEASE_MANIFEST_0.4.15.json](LTA_0.4.15/RELEASE_MANIFEST_0.4.15.json)
- Validation report: [LTA_0.4.15/RELEASE_VALIDATION_AR.md](LTA_0.4.15/RELEASE_VALIDATION_AR.md)
- Source patch: [LTA_0.4.15/Patches/0.4.14-to-0.4.15-wallet.patch](LTA_0.4.15/Patches/0.4.14-to-0.4.15-wallet.patch)
- Wallet tests: [LTA_0.4.15/Tests/test_wallet_persistence_0415.py](LTA_0.4.15/Tests/test_wallet_persistence_0415.py)

## Important repository limitation

The repository contains the historical LTA_0.4.6 patch/documentation set and release records/patches for 0.4.14 and 0.4.15. **The complete Unity source archive for 0.4.15 has not yet been mirrored into the GitHub tree.** The 0.4.15 wallet patch is real source content, but it is not a complete game checkout. Do not treat this repository alone as a complete 0.4.15 project until the full source tree is synchronized and verified.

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

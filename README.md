# LTA — Unity Migration Workspace

This repository is the preparation workspace for **LTA**, an Android-first open-world game, with Windows as the secondary target.

## Product and technology direction

- **Game:** LTA
- **Engine layer:** AUREX Engine (custom gameplay, world, tooling, and optimization systems built on Unity)
- **Runtime foundation:** Unity 6.3 LTS, subject to a local install/build verification before production lock
- **Primary platform:** Android
- **Secondary platform:** Windows PC
- **Legacy source:** WebGL2 project; preserve it unchanged and migrate useful assets, specifications, algorithms, and tests selectively.

## Important status

This repository was confirmed empty before this preparation baseline was added. These documents are planning artifacts, **not** a migrated or playable Unity project. The original WebGL2 ZIP/source is still required for a reliable file-by-file migration audit.

## Preparation documents

- `docs/PROJECT_CHARTER.md` — scope, priorities, and non-goals
- `docs/UNITY_ARCHITECTURE.md` — proposed project structure and system boundaries
- `docs/MIGRATION_PLAN.md` — safe WebGL2-to-Unity migration procedure
- `docs/ANDROID_PERFORMANCE.md` — Android-first performance strategy
- `docs/QUALITY_GATES.md` — test and release acceptance criteria

## Safety rules

1. Never overwrite or delete the original WebGL2 source.
2. Keep a verified backup before migration.
3. Migrate assets directly only when formats and licenses permit.
4. Reimplement browser-specific JavaScript/WebGL runtime systems in Unity C# where needed.
5. Mark a feature complete only after a reproducible test.
6. Do not claim an APK, Windows build, or playable feature exists until it has actually been built and tested.

## Next required input

Provide the latest WebGL2 ZIP or source archive. It will be inventoried before any code or assets are ported.

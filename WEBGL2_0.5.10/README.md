# LTA WebGL2 Runtime — 0.5.10

**Game:** Legends Through Adventures (LTA)  
**Company:** AUREX  
**Engine:** AUREX Engine  
**Primary platform:** Android  
**Runtime:** TypeScript + custom WebGL 2 + PWA

This is the separate custom WebGL2 runtime track of LTA. The repository's existing `LTA_0.4.17` folder documents the Unity 6.x track; this directory does not replace or claim to be a Unity project. Both tracks are intentionally preserved until a deliberate migration/selection decision is made.

## 0.5.10 changes

- Selectable garage tuning for Engine, Tyres, Brakes and Suspension.
- Current/next levels, clear prices and effect descriptions before purchase.
- Validation for garage proximity, sufficient credits and maximum track level.
- Successful tuning updates the vehicle simulation and autosaves progression.
- Garage tuning modal pauses simulation until closed and refreshes offers after purchase.
- Radial mobile joystick deadzone that suppresses resting drift and clamps diagonal input to the unit circle.
- Window blur clears held keyboard/touch/pointer/camera input to prevent stuck movement.
- Package and PWA service-worker cache version updated to 0.5.10.

## Source and tests

- `source-delta/files/` contains exact per-file patches from the WebGL2 0.5.9 baseline. Apply them in filename order, or concatenate them with `cat source-delta/files/*.patch > LTA_0.5.10_SOURCE_DELTA.patch`; the combined patch passed `patch --dry-run -p1` against 0.5.9 without conflicts.
- `tests/` contains the new/updated Node regression tests for garage tuning and mobile input/UI contracts.
- The full cumulative WebGL2 0.5.10 source/build distribution is delivered separately as `AUREX_ENGINE_0.5.10_LEGENDS_THROUGH_ADVENTURES_LTA.zip`; this GitHub folder is a source-delta/documentation mirror, not the full ZIP or a native APK.

## Verification

- Strict TypeScript typecheck: PASS.
- Production build: PASS.
- Runtime `.mjs` suite: **494/494 PASS** (71 files, eight ordered batches), including a second run from a fresh archive extraction.
- Focused garage/input/UI/brand/PWA checks: **29/29 PASS**.
- Local HTTP smoke from fresh extraction: **17/17 HTTP 200**.
- Browser WebGL visual acceptance and physical Android device profiling: NOT RUN.

See `RELEASE_NOTES.md`, `TEST_REPORT.md` and the top-level first-playable checklist for exact scope and remaining gates.

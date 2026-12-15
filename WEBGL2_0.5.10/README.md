# LTA WebGL2 Runtime — 0.5.10

**Game:** Legends Through Adventures (LTA)  
**Company:** AUREX  
**Engine:** AUREX Engine  
**Primary platform:** Android  
**Runtime:** TypeScript + custom WebGL 2 + PWA

This is the separate custom WebGL2 runtime track of LTA. The repository's `LTA_0.4.17` folder documents the Unity 6.x line; this directory does not replace or claim to be a Unity project. Both histories are preserved separately.

## 0.5.10 changes

- Selectable garage tuning for Engine, Tyres, Brakes and Suspension.
- Current/next levels, prices and effect descriptions before purchase.
- Validation for garage proximity, sufficient credits and maximum track level.
- Successful tuning updates vehicle simulation multipliers and autosaves progression.
- Garage modal pauses simulation until closed and refreshes offers after purchase.
- Radial mobile joystick deadzone suppresses resting drift and clamps diagonal input to the unit circle.
- Window blur clears held keyboard/touch/pointer/camera input to prevent stuck movement.
- Package and PWA service-worker cache version updated to 0.5.10.

## Source and tests

The GitHub folder is a documentation/test mirror and does not contain the complete cumulative WebGL2 source tree or ZIP. The complete source/build distribution is delivered separately as `AUREX_ENGINE_0.5.10_LEGENDS_THROUGH_ADVENTURES_LTA.zip`. No partial patch set is published here; use the verified archive as the source-of-truth for this release.

`tests/` contains the new/updated Node regression tests for garage tuning and mobile input/UI contracts.

## Verification

- Strict TypeScript typecheck: PASS.
- Production build: PASS.
- Runtime `.mjs` suite: **494/494 PASS** (71 files, eight ordered batches), including a second run from a fresh archive extraction.
- Focused garage/input/UI/brand/PWA checks: **29/29 PASS**.
- Local HTTP smoke from fresh extraction: **17/17 HTTP 200**.
- Browser WebGL visual acceptance and physical Android device profiling: NOT RUN.

See `RELEASE_NOTES.md` and `TEST_REPORT.md` for scope and remaining gates.

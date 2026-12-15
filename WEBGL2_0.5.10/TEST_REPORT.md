# Test Report — AUREX Engine 0.5.10 / LTA

## Build checks
- Strict TypeScript typecheck: PASS (`npm run typecheck`).
- Production TypeScript build: PASS (`npm run build`).
- Service worker precache regenerated from build output: 75 JavaScript modules.

## Runtime regression suite
The 71 `.test.mjs` files were executed in eight ordered, non-overlapping batches. The same batches were repeated from a cleanly extracted release ZIP.

| Batch | Test files | Assertions | Result |
|---|---:|---:|---|
| 1 | 10 | 51 | PASS |
| 2 | 10 | 71 | PASS |
| 3 | 10 | 59 | PASS |
| 4 | 10 | 79 | PASS |
| 5 | 10 | 93 | PASS |
| 6 | 10 | 76 | PASS |
| 7 | 10 | 61 | PASS |
| 8 | 1 | 4 | PASS |
| **Total** | **71** | **494** | **494 PASS / 0 FAIL** |

## Focused regression
- Garage / joystick / interaction UI / startup brand: **20/20 PASS**.
- PWA/service-worker checks: **9/9 PASS**.
- Combined focused verification: **29/29 PASS**.

## Clean extraction verification
- Release ZIP extracted to a fresh directory: PASS.
- `npm run typecheck`: PASS from extracted source.
- `npm run build`: PASS from extracted source; precache regenerated with 75 JavaScript modules.
- Runtime suite after extraction: **494/494 PASS**, zero failures.
- Focused tests after extraction: **29/29 PASS**.

## HTTP smoke
- Static server from clean extraction: **17/17 HTTP 200** for game shell, manifest, service worker, compiled app/input/progression/UI modules, LTA brand assets, release reports and regression tests.

## Device / visual scope
- Chromium/WebGL2 visual sign-off: NOT RUN.
- Physical Android install or play test: NOT RUN.
- Sustained FPS, thermals, GPU/RAM, battery: NOT MEASURED.
- APK build: NOT PRODUCED.

This Node test report covers deterministic logic and source contracts; it does not substitute for visual or physical-device acceptance.

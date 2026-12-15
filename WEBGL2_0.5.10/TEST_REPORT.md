# Test Report — AUREX Engine 0.5.10 / LTA

## Build checks
- Strict TypeScript typecheck: PASS (`npm run typecheck`).
- Production TypeScript build: PASS (`npm run build`).
- Service worker precache regenerated from build output: 75 JavaScript modules.

## Runtime regression suite
The 71 `.test.mjs` files were executed in eight ordered, non-overlapping batches to avoid a single long-running Node process. The same eight batches were repeated from a cleanly extracted release ZIP, with identical results.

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
`node --test tests/startup-brand.test.mjs tests/input-joystick-deadzone.test.mjs tests/vehicle-upgrade-shop.test.mjs tests/interaction-ui-contract.test.mjs`

- Tests: 20
- Passed: 20
- Failed: 0

This focused run covers the touch deadzone, diagonal vector bounds, invalid input handling, garage offer visibility and pricing, explicit upgrade selection, insufficient credits, garage proximity, max level, modal pause, interaction dispatch and LTA brand/first-session guide contracts.

## Clean extraction verification
- Release ZIP extracted to a fresh directory: PASS.
- `npm run typecheck`: PASS from extracted source.
- `npm run build`: PASS from extracted source; precache regenerated with 75 JavaScript modules.
- Runtime suite after extraction: **494/494 PASS**, zero failures.
- Focused tests after extraction: **29/29 PASS**.

## HTTP smoke
- Local static server started from the clean extraction: **17/17 HTTP 200** for the game shell, manifest, service worker, compiled app/input/progression/UI modules, LTA brand assets, release reports and the two new regression tests.

## Device / visual scope
- Chromium/WebGL2 visual sign-off: NOT RUN.
- Physical Android install or play test: NOT RUN.
- Sustained FPS, thermals, GPU/RAM, battery: NOT MEASURED.
- APK build: NOT PRODUCED.

Automated Node tests validate deterministic logic and source contracts; they do not substitute for visual or physical-device acceptance.

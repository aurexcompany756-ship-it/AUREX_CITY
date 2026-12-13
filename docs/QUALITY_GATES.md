# LTA Quality Gates

## Gate 0 — project integrity
- Unity editor version is pinned.
- Packages are version-controlled and reviewed.
- Project opens without compilation errors.
- A clean checkout can reproduce the project setup.
- No original WebGL2 source is overwritten.

## Gate 1 — core interaction
- Player can move, run, jump, and stop reliably.
- Camera collision and mode switching behave correctly.
- Touch controls work on the target screen aspect ratios.
- Keyboard and controller input remain available on Windows.

## Gate 2 — vehicle loop
- Player can enter and exit a vehicle safely.
- Vehicle acceleration, steering, braking, suspension, and collision are controllable.
- Vehicle reset/recovery handles bad terrain and water boundaries.
- No persistent input lock occurs after entering or exiting.

## Gate 3 — vertical slice
- One small region loads and unloads correctly.
- One NPC can idle, move, and respond to a basic interaction.
- One activity/mission can start, progress, fail, and complete.
- Basic save/load restores supported state.
- No critical errors during a 20-minute test session.

## Gate 4 — Android
- Development build installs and launches on a real device.
- Touch controls are usable.
- Memory, CPU, GPU, thermals, and battery are measured.
- Quality tiers change actual settings and are verified.
- No critical crash or progression blocker in the test route.

## Gate 5 — Windows
- Build launches on a clean test environment.
- Keyboard/mouse controls work.
- Graphics settings and save data behave correctly.

## Gate 6 — content expansion
- New regions pass streaming and memory checks.
- New asset packs pass visual, technical, and license review.
- Mission choices and consequences are covered by tests.
- Regression suite remains green.

## Reporting rules

Every milestone report must distinguish:
- implemented;
- tested and passed;
- tested and failed;
- not yet tested;
- blocked by missing assets, hardware, or user input.

Never describe a planned feature as implemented or a local Editor test as proof of Android performance.

# Historical LTA feature merge audit

- 0.4.6 dynamic per-wheel load transfer: merged into the 0.4.5 baseline, with independent reference tests.
- 0.4.15 durable wallet: adapted to the current AurexSaveStore and current Save Schema v5; legacy profile credits migrate only if no wallet file exists.
- 0.4.14 district expansion: this release adds four related streamable greybox districts, but does not claim to reproduce the inaccessible full 0.4.14 source package.
- 0.4.16 PlaySession/pause/autosave and profile schema v9: not copied blindly because dependencies and save contracts differ from 0.4.5.
- 0.4.17 FirstRunController/Android settings: not copied blindly because it depends on services and UI contracts absent from the 0.4.5 baseline.
- 0.4.18 full source archive: not available in Library; only a checksum record was found.
- WebGL2 AUREX Engine source remains a separate runtime and is not mixed into Unity C#.

Do not downgrade Save Schema v5 or replace newer services with older source without a complete dependency audit.

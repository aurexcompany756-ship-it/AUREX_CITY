# LTA 0.4.6 — Dynamic Wheel Load & Vehicle Dynamics

## New in this release
- Added per-wheel sprung-mass load transfer from longitudinal acceleration/braking and lateral acceleration.
- Added reusable chassis geometry parameters to vehicle handling profiles: wheelbase, track width and centre-of-gravity height.
- Integrated the calculated dynamic normal load into lateral tyre force, longitudinal tyre force and the combined friction-circle limit.
- Kept suspension spring/damper forces separate from the estimated tyre normal-load distribution; this is a game-oriented approximation, not a full multibody suspension solver.
- Added deterministic editor assertions for acceleration/braking transfer signs, left/right transfer, front/rear transfer, bounded inputs and non-negative wheel load.
- Added an independent Python reference suite for the new equations.

## Quality boundary
The new load-transfer equations are source-integrated and reference-tested. Unity C# compilation, Play Mode vehicle handling, wheel-load instrumentation, Android profiling and physical-device testing remain mandatory before declaring the handling calibrated.

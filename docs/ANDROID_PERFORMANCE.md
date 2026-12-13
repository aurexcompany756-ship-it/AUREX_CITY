# Android-First Performance Policy

## Target approach

Do not choose a single graphics target for every phone. Define scalable device tiers only after profiling representative hardware.

Suggested tiers:
- Low: reduced view distance, shadows, effects, crowd density, and texture quality.
- Medium: balanced view distance, selective shadows, moderate simulation density.
- High: improved materials, effects, shadows, and density where thermals permit.

Exact device requirements and frame-rate targets must be set after the user confirms available test hardware and after baseline profiling.

## Performance budgets to measure

- CPU main-thread and render-thread time.
- GPU frame time.
- Memory and texture residency.
- Loading and scene-transition time.
- Thermal throttling during sustained play.
- Battery use during a representative session.
- Garbage collection and runtime allocations.
- Physics and active rigidbody counts.
- NPC, traffic, and animation update cost.

## World scalability

- Stream regions with explicit load/unload boundaries.
- Use LODs and impostors where appropriate.
- Keep distant simulation lightweight.
- Pool frequently spawned objects only where profiling justifies it.
- Use occlusion and culling based on measured scenes.
- Avoid keeping every NPC, vehicle, and interior active simultaneously.

## Graphics policy

- Prefer baked or mixed lighting where it meets visual goals.
- Make real-time shadows configurable and selective.
- Use reflection and water quality tiers.
- Avoid desktop-only assumptions.
- Validate materials and shaders on actual Android devices.
- Do not select a render pipeline until the vertical slice has been tested.

## Release gate

A feature is not mobile-ready because it runs in the Unity Editor. It must be profiled in a development build on a real Android device under a repeatable test scenario.

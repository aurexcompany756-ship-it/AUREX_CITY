# Proposed Unity Architecture

This is the target architecture proposal. It becomes implementation truth only after the project is created and verified in the selected Unity editor version.

## Repository layout

```text
LTA/
  Assets/
    _Project/
      Art/
      Audio/
      Materials/
      Prefabs/
      Scenes/
      Settings/
      UI/
    AUREX/
      Core/
      Input/
      Characters/
      Camera/
      Vehicles/
      World/
      Streaming/
      AI/
      Interaction/
      Save/
      Diagnostics/
      Editor/
    Game/
      Activities/
      Missions/
      Locations/
      Items/
      Factions/
    Tests/
      EditMode/
      PlayMode/
  Packages/
  ProjectSettings/
  UserSettings/             # local-only; do not commit
  docs/
```

## Architectural layers

### 1. AUREX Core
- Startup/bootstrap and scene flow.
- Service registration with explicit ownership.
- Configuration and quality profiles.
- Save-game interfaces and versioned data.
- Logging, diagnostics, and crash context.
- Feature flags for staged rollout.

### 2. Player
- Input abstraction (touch, keyboard, controller).
- Character locomotion and interaction.
- Camera modes and camera collision.
- Animation state coordination.
- Accessibility and remappable controls.

### 3. Vehicles
- Vehicle input abstraction.
- Ground vehicle controller and tuning data.
- Enter/exit interaction.
- Damage and recovery interfaces.
- Mobile-friendly physics budgets.
- Future vehicle types isolated behind interfaces.

### 4. World
- World coordinates and region metadata.
- Additive scene/region loading.
- Distance-based activation and deactivation.
- Level-of-detail and occlusion strategy.
- Persistent state for important world objects.
- Navigation data partitioned by region.

### 5. Simulation
- NPC schedules and lightweight ambient behavior.
- Traffic spawning and despawning.
- Animal behavior.
- Police response as a configurable gameplay system.
- Simulation tiers based on distance and importance.

### 6. Gameplay
- Interaction framework.
- Activities and mission state machines.
- Choice/consequence records.
- Inventory, economy, and phone/map interfaces.
- Boss encounters and authored set pieces.

### 7. Online (later, isolated)
- Session/room abstraction.
- Authority and synchronization design.
- Server validation and anti-cheat considerations.
- No online dependency in the offline core.

## Dependency rules

- Core must not depend on Game-specific mission content.
- World streaming must not depend on UI implementation.
- Gameplay features use interfaces rather than reaching into unrelated systems.
- Online code remains optional and isolated.
- Asset packs must be reviewed before adoption; avoid duplicate input, camera, save, or vehicle frameworks.

## Scene strategy

Start with a small bootstrap scene and one vertical-slice region. Use additive region scenes only after profiling proves the need and the loading boundaries are understood.

## Rendering strategy

Choose the render pipeline only after a device test matrix and required asset compatibility review. Do not assume that the most expensive desktop rendering features are appropriate for Android.

## Assembly definition strategy

Use separate assemblies for AUREX Core, World, Player, Vehicles, Gameplay, and Tests when the codebase is large enough to benefit. Keep dependencies one-directional and avoid circular references.

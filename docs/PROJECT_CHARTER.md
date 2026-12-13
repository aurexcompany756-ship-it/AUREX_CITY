# LTA Project Charter

## Vision

Create a large, believable, exploration-focused open-world sandbox with a strong mobile-first foundation. The world should feel authored and varied rather than repetitive or procedurally generic.

## Platform order

1. Android first.
2. Windows PC second.

Every foundational feature must be designed with scalable quality settings and a practical mobile fallback.

## Core experience

- Free exploration without requiring a linear main campaign.
- Walking, running, first-person and third-person camera options.
- Vehicles and varied driving activities.
- Living world: pedestrians, traffic, animals, ambient activities, and responsive NPCs.
- Side activities, emergent encounters, secrets, and discoverable locations.
- Optional dramatic missions and encounters with meaningful player choices where authored.
- Enterable interiors where they can be made useful and believable.
- Water, boats, swimming, environmental boundaries, and safe recovery behavior.
- Offline solo play as the reliable baseline.
- Later multiplayer rooms/co-op only after the single-player simulation is stable.

## World direction

A modern coastal region connected to varied districts and landscapes: dense city, suburbs, villages, industrial areas, ports, beaches, islands, highways, desert, mountains, forests, and remote scenic routes.

The world should use authored landmarks and modular kits carefully. Procedural tools may support variation and streaming, but must not replace deliberate level design.

## AUREX Engine

AUREX Engine is the reusable technology and tooling layer built on Unity. It is not a separate rendering engine and it is not the game title.

Shared foundations may later support other genres, including a dedicated competitive shooter framework. Shooter-specific rules must remain modular and must not burden or destabilize LTA's open-world systems.

## Non-goals for the first playable milestone

- A complete continent-sized world.
- Full online multiplayer.
- Every interior being enterable.
- Final visual quality across all device classes.
- A complete vehicle catalog.
- A finished mission library.

The first milestone proves the core loop and performance on a real Android device.

## Product principles

- Preserve useful legacy work.
- Prefer proven, maintainable systems over unnecessary custom reinvention.
- Avoid incompatible asset packs and uncontrolled dependencies.
- Do not use placeholder content as if it were final art.
- Do not report untested features as complete.

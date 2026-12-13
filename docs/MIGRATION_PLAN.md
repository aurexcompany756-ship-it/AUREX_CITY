# WebGL2 to Unity Migration Plan

## Rule zero: preserve the source

The original WebGL2 project is read-only during migration. Create at least two verified copies:
- untouched archive backup;
- working extraction for inventory and conversion.

Record archive filename, size, checksum, and extracted file count.

## Phase A — inventory

For every file, record:
- path and extension;
- size;
- likely role;
- dependency/license notes if known;
- proposed action: copy, convert, reimplement, reference only, or archive;
- validation status.

Identify:
- GLB/glTF models and textures;
- audio;
- maps and level data;
- JavaScript/TypeScript source;
- shaders;
- input/UI code;
- physics and vehicle logic;
- AI/navigation logic;
- tests and build scripts;
- third-party dependencies and licenses.

## Phase B — migration classification

### Usually reusable with validation
- GLB/glTF models;
- PNG/JPEG/TGA textures;
- WAV/OGG audio;
- authored reference images and design documents;
- JSON data and tuning tables after schema review;
- source art files supported by Unity importers.

### Usually requires conversion or re-authoring
- WebGL shader code;
- browser-specific UI and DOM code;
- JavaScript/TypeScript runtime systems;
- WebGL buffer and rendering abstractions;
- browser storage and networking;
- physics code tied to the old runtime.

### Reimplement in Unity where appropriate
- player controller and input;
- camera rig;
- vehicle physics integration;
- world streaming;
- NPC simulation;
- save/load;
- touch UI;
- scene lifecycle and asset loading.

## Phase C — asset validation

For each imported asset:
- confirm scale and orientation;
- inspect materials and texture assignments;
- verify mesh hierarchy and animation rigs;
- check polygon/texture budgets;
- check license and redistribution rights;
- test on Android, not only in the Editor.

## Phase D — vertical-slice migration

Port only what is needed to prove:
1. player movement;
2. camera and touch input;
3. one drivable vehicle;
4. a small outdoor test area;
5. basic interaction;
6. one NPC;
7. save/reload of a small amount of state.

Do not port every legacy subsystem before this slice works.

## Phase E — regression

Translate legacy tests into Unity EditMode/PlayMode tests where applicable. Preserve original test reports as historical evidence, not as proof that the Unity implementation passes.

## Phase F — acceptance and cutover

Only declare migration complete when:
- all selected assets are accounted for;
- the vertical slice passes tests;
- Android build installs and launches on a real device;
- Windows build launches;
- known omissions are documented;
- source archive and rollback instructions are verified.

## Current blocker

The GitHub repository was empty when this preparation baseline was created. The latest WebGL2 ZIP/source archive is still needed to perform the actual inventory and migration.

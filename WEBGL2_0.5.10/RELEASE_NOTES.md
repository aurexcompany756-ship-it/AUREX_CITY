# AUREX Engine 0.5.10 — Legends Through Adventures (LTA)

**Game:** Legends Through Adventures (LTA)  
**Company:** AUREX  
**Reusable engine:** AUREX Engine  
**Primary target:** Android  
**Runtime:** TypeScript + custom WebGL 2 browser runtime / PWA

## Summary

This cumulative update improves the workshop and touch-input loop ahead of the first playable Android slice. It preserves the 0.5.9 Old Harbor start, first optional NPC story flow, contextual action dispatcher, PWA shell and prior physics/world systems.

## Changes

### Selectable vehicle tuning
- Garage offers four independent upgrade tracks: Engine, Tyres, Brakes and Suspension.
- Each offer displays current level, next level, price and a short explanation of its effect.
- The player chooses which upgrade to buy; there is no silent automatic selection in the new UI flow.
- Purchases validate that the player is within the authored garage, has enough credits and has not already maxed the track.
- A successful purchase updates the vehicle's runtime upgrade multipliers and autosaves progression.
- The garage panel pauses simulation until dismissed and refreshes after each purchase.

### Mobile input reliability
- Added a radial joystick deadzone to suppress resting drift and smoothly remap the usable range.
- Diagonal input preserves direction while staying inside the unit circle, avoiding a stronger diagonal than forward/back movement.
- Window blur clears held keys, joystick, touch toggles, pointer drag and camera deltas to prevent stuck input after switching apps.

### Release identity
- Package and offline service-worker cache version are bumped to 0.5.10.
- Build continues to auto-discover and precache emitted JavaScript modules.

## Verification

- `npm run typecheck`: PASS.
- `npm run build`: PASS.
- Node `.mjs` runtime regression suite: **494/494 PASS**, split into eight ordered, non-overlapping batches.
- Focused garage, joystick, interaction UI and startup-brand suite: **20/20 PASS**.
- PWA/service-worker suite: **9/9 PASS** (combined focused validation 29/29).
- Clean ZIP extraction: TypeScript typecheck/build PASS; runtime suite **494/494 PASS**; HTTP smoke **17/17 HTTP 200**.
- Physical Android install, touch ergonomics, FPS, thermal and battery acceptance: NOT RUN.
- Chromium/WebGL visual sign-off: NOT RUN / environment limitation.

## Not included / honest limits

- No professional character or vehicle GLB art has been added in this release; active scene models are still procedural prototypes.
- No skeletal skinning or imported character animation clips are claimed.
- No APK is produced; this remains a browser WebGL 2 runtime with PWA install support.
- No actual Android handset performance result is claimed.

## Next first-playable target

Integrate one production-ready vehicle mesh into the existing named rig parts, measure the four tuning tracks through deterministic driving scenarios, add a rigged protagonist and animation controller, and validate the Old Harbor interaction-to-mission-to-save loop in a real Android browser.

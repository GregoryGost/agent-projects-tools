---
name: game-vfx
description: "Design and assess real-time effect lifecycles, visual feedback, scalability, visibility and rendering cost."
---

# Game Visual Effects

Apply when the target selects `game_vfx.md + game-vfx` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_vfx.md`

The mutual `game_vfx.md ↔ game-vfx` pair is intentional.

## Workflow

1. Trace the triggering event, time base, transform space, attachment, parameters and ownership. Check prediction, duplicate events and corrections where relevant.
2. Inspect onset, anticipation, peak, decay, interruption and reactivation against the actual game state. Test moving emitters, camera cuts and teleports.
3. Measure visibility at intended distances and contrasts from representative gameplay cameras. Probe low quality, off-screen return, dense overlap and reduced effects.
4. Separate CPU scheduling, simulation, draw submission, transparency overdraw and memory costs. Compare repeatable captures with the same view and workload.
5. Verify release and reuse after the source disappears. Report signal loss separately from a cosmetic mismatch and a performance regression.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Provide timed evidence, camera and quality settings, surviving gameplay cues, measured cost and lifecycle state after cancellation or reuse.

## Optional coordination

Use independently active `game-accessibility`, `unreal-rendering` and `unreal-performance` for player barriers and target-specific measurement.

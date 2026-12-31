---
name: game-audio
description: "Design and verify interactive audio events, spatial cues, transitions, voice limits and mixing."
---

# Game Audio

Apply when the target selects `game_audio.md + game-audio` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_audio.md`

The mutual `game_audio.md ↔ game-audio` pair is intentional.

## Workflow

1. Map each cue to a player need and its gameplay event. Specify start, parameter updates, pause, cancellation, release and teardown.
2. Trace the source through event delivery, voice allocation, spatial processing, bus routing and output. Locate the first point where a missing or duplicated cue diverges.
3. For continuous sound, separate speed, load and surface parameters. Check transitions, loop boundaries, late data and reset. Verify parameter units and source cadence.
4. Compare near and far, interior and exterior, obstructed and open, camera swaps, mono and supported multichannel output. Exercise quiet and dense scenes.
5. Measure voice usage, decode or stream pressure and onset where available. State which measurements came from traces and which required listening.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Identify the event, emitter, listener, output, concurrency conditions, audible or measured result and cleanup. Mark missing listening or device evidence explicitly.

## Optional coordination

Use active `game-accessibility` for equivalent cues and the selected editor and performance materials for implementation and profiling.

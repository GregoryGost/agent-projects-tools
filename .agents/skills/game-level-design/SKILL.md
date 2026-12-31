---
name: game-level-design
description: "Plan and assess playable spaces, traversal metrics, blockouts, routes, sightlines and recovery."
---

# Game Level Design

Apply when the target selects `game_level_design.md + game-level-design` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_level_design.md`

The mutual `game_level_design.md ↔ game-level-design` pair is intentional.

## Workflow

1. Sketch a graph of entry, objective, decision points, locks, optional routes and return paths. Mark irreversible transitions and the information visible before them.
2. Calibrate traversal with the intended controller and camera. Measure clearances, stopping and turning envelopes, slopes and time to interact at relevant speeds.
3. Use an authorized blockout or supplied evidence to test the critical path and a recovery route before detailing. Check approach from both directions where allowed.
4. Repeat with the final assets and collision. Inspect camera clipping, landmarks under changing visibility, moving obstacles, AI routes and unloaded boundaries as applicable.
5. Locate the first failed decision or contact. Attribute it to layout, control, missing information or presentation before recommending a change.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Identify route, configuration, direction, limiting pose, measured clearance or time and observed recovery. Report untested traversal modes separately.

## Optional coordination

Coordinate with active `game-playtesting` for navigation observations and `unreal-world` for engine-specific streaming. Keep physical surface response with the selected simulation materials.

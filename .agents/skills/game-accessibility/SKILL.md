---
name: game-accessibility
description: "Check game access across controls, sensory channels, navigation, comprehension and adjustable difficulty."
---

# Game Accessibility

Apply when the target selects `game_accessibility.md + game-accessibility` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_accessibility.md`

The mutual `game_accessibility.md ↔ game-accessibility` pair is intentional.

## Workflow

1. Identify a goal and map the senses, timing, precision, memory and input patterns each step assumes. Prioritize barriers that stop progress.
2. Trace first run and settings access using one supported device at a time. Check focus order, return location, remapping conflicts, glyph changes and accessible reset.
3. Probe long holds, rapid repetition, simultaneous actions and strict timing. Verify alternatives preserve intended decisions. Test paused and interrupted input.
4. Inspect readable size in the target viewing context, longest localization, contrast over moving backgrounds, captions, direction indicators and reduced effects.
5. Return the failed step, missing cue or operation, covered configurations and evidence needed from representative users.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Report each blocked or assisted task with build, input, settings, cue and outcome. Distinguish guidelines checked from unmet formal or user validation.

## Optional coordination

Use active `game-audio` and `game-vfx` for signal delivery, `unreal-ui` for focus behavior and `game-playtesting` for observed outcomes.

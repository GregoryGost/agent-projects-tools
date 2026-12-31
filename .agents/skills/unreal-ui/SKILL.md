---
name: unreal-ui
description: "Use for UE 5.9 UMG, Slate, CommonUI input and focus, MVVM, accessibility and UI performance."
---

# Unreal UI

Use only for Unreal Engine 5.9.x within the enabled **Unreal UI Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_ui.md + unreal-ui` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_ui.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_ui.md` and `unreal-ui` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Map the screen from player and model through the live widget tree to the action that should change state.
2. Trace focus, input consumption, activation, updates and removal across one complete interaction. Compare the actual device paths.
3. Verify visual layout and actionable behavior at the required sizes, including repeated open, dismissal and focus recovery.

## Access to gameplay information

Exercise first launch, settings, remapping, pause, failure and return using one supported device at a time. Verify prompts after rebinding, localized text at target scale, subtitle overlap, focus restoration and input leakage when a modal closes.

With `game-accessibility` active, repeat a time-sensitive task with audio muted and reduced motion. Check whether a durable cue still carries urgency and direction. Report which observations came from navigation tests and which require player evidence.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Focus, navigation and input ownership](references/focus-and-input.md)
- [Widget data flow and cost](references/data-and-cost.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected `unreal-blueprints` for Widget Blueprint graphs, `unreal-cpp` for native Slate, `unreal-performance` for traces and `apple-hig-design` for applicable project-approved design guidance.

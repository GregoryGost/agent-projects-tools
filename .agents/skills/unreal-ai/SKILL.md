---
name: unreal-ai
description: "Use for UE 5.9 NPC decision logic, Behavior Trees, StateTree, EQS, perception, navigation and Mass AI."
---

# Unreal AI

Use only for Unreal Engine 5.9.x within the enabled **Unreal AI Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_ai.md + unreal-ai` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_ai.md`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_ai.md` and `unreal-ai` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Follow a stimulus through perception, target choice, active nodes or states, navigation request and final observed action.
2. Inspect state changes and outstanding requests around an abort, possession change or invalidated target. Locate the first divergent decision.
3. Verify normal completion and interruption with a missing target, unreachable path or contested resource.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Behavior Tree and StateTree decisions](references/decisions.md)
- [Perception, queries and movement](references/navigation-and-scale.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use `unreal-world`, `unreal-networking`, `unreal-animation` and `unreal-performance` only if independently active for streamed navigation, replication, movement presentation or population costs.

---
name: unreal-gas
description: "Use for UE 5.9 Gameplay Ability System components, abilities, effects, tags, attributes and prediction."
---

# Unreal Gameplay Ability System

Use only for Unreal Engine 5.9.x within the enabled **Unreal Gameplay Ability System Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_gas.md + unreal-gas` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_gas.md`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_gas.md` and `unreal-gas` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Inventory ASC, owner, avatar, Ability Specs, active effects, attributes and listeners before activation.
2. Follow grant, activation checks, commit, task callbacks and termination. Trace which tags and resources are owned by this activation.
3. Compare the result of success, failure and interruption, including a delayed callback after avatar replacement.
4. Verify final attributes, effects, tags, cooldowns and cleanup on each participating role.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [From grant to completion](references/activation.md)
- [Effects, attributes and correction](references/effects-and-prediction.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently active `unreal-networking` for replicated flows, `unreal-cpp` for native Attribute Sets and calculations, `unreal-blueprints` for ability graphs and `unreal-animation` for montage tasks.

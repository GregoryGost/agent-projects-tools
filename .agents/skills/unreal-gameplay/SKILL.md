---
name: unreal-gameplay
description: "Use for UE 5.9 Gameplay Framework, possession, Enhanced Input, timers, travel and SaveGame."
---

# Unreal Gameplay

Use only for Unreal Engine 5.9.x within the enabled **Unreal Gameplay Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_gameplay.md + unreal-gameplay` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_gameplay.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_gameplay.md` and `unreal-gameplay` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Follow a user action from the local player through the controller or component to the authority, observable state and feedback.
2. Map each piece of state to creation, possession, unpossession, travel, teardown and restore. Check an existing project pattern first.
3. Exercise the relevant spawn, replacement or restore transition, checking for duplicate input, stale state and missed events.

## Mechanic and feedback ownership

Follow one action from intent to predicted feedback, authorization, cost, committed change and visible outcome. Try rejection, a repeated input, interruption, possession change and reload. Check that rollback removes provisional rewards and cues without removing a later valid outcome.

For an active `game-design` or `game-economy` profile compare the resulting decision and ledger with the declared player rules. Confirm that changing a cosmetic component alone cannot grant an action or duplicate a reward.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Choosing the state owner](references/ownership-and-travel.md)
- [Input routing and saved state](references/input-and-persistence.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

With independent selection, use `unreal-networking` for replication, `unreal-gas` for abilities, `unreal-ui` for focus and `unreal-blueprints` or `unreal-cpp` for implementation.

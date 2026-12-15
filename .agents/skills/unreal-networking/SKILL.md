---
name: unreal-networking
description: "Use for UE 5.9 multiplayer ownership, RPCs, replication, prediction and multi-client validation."
---

# Unreal Networking

Use only for Unreal Engine 5.9.x within the enabled **Unreal Networking Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_networking.md + unreal-networking` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_networking.md`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_networking.md` and `unreal-networking` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Draw the path from local input to the owning actor, authority, replicated state and each observer. Check dedicated-server behavior separately from listen-host shortcuts.
2. Identify transient cues versus recoverable state. Inspect role, ownership, relevancy, dormancy and the selected replication backend.
3. Reproduce with distinct owning and non-owning clients, including the relevant join or ownership transition.
4. Verify authoritative results and client convergence under the selected delay, loss and reconnect cases.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [State, events and delivery](references/replication.md)
- [Prediction and multiplayer acceptance](references/prediction-and-sessions.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected `unreal-gas` for predicted abilities, `unreal-physics` for simulated movement, `unreal-testing` for orchestration and `network-core` for actual transport work.

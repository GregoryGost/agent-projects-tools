---
name: unreal-physics
description: "Use for UE 5.9 Chaos, collision queries, physics assets, constraints, sub-stepping, cloth and destruction."
---

# Unreal Physics

Use only for Unreal Engine 5.9.x within the enabled **Unreal Physics Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_physics.md + unreal-physics` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_physics.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_physics.md` and `unreal-physics` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Reproduce from a known transform, velocity, frame rate and pair of interacting bodies. Identify the first incorrect observation.
2. Compare query parameters, shape and channel responses with simulation and event generation. Trace all movement writers across the failing step.
3. Verify event order and final motion within the declared tolerance across representative frame intervals.

## Coupled simulation

Replay a one-shot impulse and a sustained load separately. Compare the integrated momentum change with the known exchange, accounting for gravity and contacts. Check callback timing, sleeping, wake-up, separation and the first recontact. Trace any load carried across a reset.

Vary solver steps with the same render cadence, then render cadence with unchanged physics. Inspect raw body state before interpolation. Use active `simulation-core` and `simulation-validation` for convergence and external validity, and selected vehicle profiles for subsystem probes.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Collision queries and notifications](references/queries-and-events.md)
- [Chaos simulation and authored bodies](references/chaos.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected `unreal-animation` for physical animation, `unreal-networking` for correction, `unreal-editor` for authored assets and `unreal-performance` for solver cost.

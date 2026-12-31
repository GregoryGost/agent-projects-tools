---
name: unreal-animation
description: "Use for UE 5.9 Animation Blueprints, Control Rig, IK, root motion, Motion Matching and experimental UAF."
---

# Unreal Animation

Use only for Unreal Engine 5.9.x within the enabled **Unreal Animation Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_animation.md + unreal-animation` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_animation.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_animation.md` and `unreal-animation` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Identify the mesh and animation instance, source and target skeletons, graph, active slots, root movement and expected contact points.
2. Trace a problematic frame through state selection, blending, retargeting, procedural changes, deformation and final world movement.
3. Compare representative transitions, interruptions and contacts in motion on the target rig and relevant LODs.

## Animation driven by simulation

Trace the source sample time, frame conversion, parent transform, local bone update and final displayed pose. Compare rest, maximum travel, reversal and a paused frame. Recheck a mirrored part and a reduced bone set. Interpolation should follow the intended state without modifying physics.

After interruption, possession change or LOD transition, inspect stale samples, discontinuities and duplicate effects. Match a contact cue to its actual event before changing animation timing.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Pose selection and evaluation](references/graphs-and-evaluation.md)
- [Retargeting, events and deformation](references/retarget-and-motion.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Coordinate with independently active `unreal-blueprints` for graph authoring, `unreal-networking` for movement correction, `unreal-performance` for evaluation cost and `blender-unreal` for source export.

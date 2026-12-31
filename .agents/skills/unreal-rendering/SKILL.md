---
name: unreal-rendering
description: "Use for UE 5.9 renderer selection, RHI, RDG, shaders, Nanite, Lumen and platform visual validation."
---

# Unreal Rendering

Use only for Unreal Engine 5.9.x within the enabled **Unreal Rendering Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_rendering.md + unreal-rendering` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_rendering.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_rendering.md` and `unreal-rendering` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Freeze a reproducible view and resolve active renderer, device settings, loaded data and material overrides.
2. Isolate geometry, shading, lighting, texture residency and composition with supported views or captures. Inspect pass dependencies for native rendering changes.
3. Compare visual output and frame cost on the affected target, including cooked shader and fallback paths when required.

## Dynamic meshes and effects

Use the same pose and camera before and after displacement. Probe extreme travel, silhouette, shadow, motion and screen-edge culling. Compare material parameters with the physical sample time and inspect both render and actual contact surfaces.

For overlapping effects follow one cue at target resolution through translucency, exposure and post-processing. Compare coverage and lifetime with performance traces. Use `game-vfx` when active for cancellation, pooling and alternative visual signals.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Geometry, materials and lighting](references/rendering-paths.md)
- [Render passes and first-use stalls](references/rdg-and-shaders.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently active `unreal-cpp` for native rendering code, `unreal-editor` for material asset work, `unreal-build` for cook or PSO packaging and `unreal-performance` for measurement.

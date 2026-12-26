---
name: blender-unreal
description: "Use for Blender 5.2 LTS or 5.3 to UE 5.9.x mesh, material, collision, skeleton, animation and reimport workflows."
---

# Blender → Unreal Engine

Use only for export from Blender 5.2.x LTS or 5.3.x to Unreal Engine 5.9.x within the enabled **Blender → Unreal Engine Profile** in `AGENT_PROJECT.md`. Require the exact `blender_unreal.md + blender-unreal` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/blender_unreal.md`
- `blender-core`
- `.agents/rules/blender_core.md`

The mutual dependency between `blender_unreal.md` and `blender-unreal` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Read the Blender source and export preset, comparable target asset and destination import contract. Resolve the real unit and orientation policy on both sides.
2. Select runtime geometry, collision or animation data and evaluate dependencies. Compare exported dimensions, channels and hierarchy to the source.
3. Inspect the approved target import or reimport for overrides, deformation, collision and rendering. Isolate losses at source, interchange or importer.
4. Report Blender, exported-file and Unreal verification separately, including any unavailable destination checks.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Export geometry, collision and surfaces](references/geometry-and-surfaces.md)
- [Skeletons, clips and reimport](references/skeletal-and-reimport.md)
- [Review checklist](references/review-checklist.md)
- [Machine assemblies and reimport](references/mechanical-assets.md).
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently active `blender-modeling`, `blender-materials-texturing`, `blender-rigging-animation` or `blender-mcp` on the source side. Coordinate UE-owned changes with selected `unreal-editor`, `unreal-animation`, `unreal-physics` and `unreal-rendering` profiles.

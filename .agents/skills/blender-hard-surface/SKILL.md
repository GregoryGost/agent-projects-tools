---
name: blender-hard-surface
description: "Model and review hard-surface parts in Blender 5.2 LTS or 5.3 using editable booleans, bevels, subdivision and controlled shading."
---

# Blender Hard Surface

## Required Dependencies

Required skills:

- `blender-modeling`.

Required rules:

- `.agents/rules/blender_modeling.md`.
- `.agents/rules/blender_hard_surface.md`.

The mutual `blender_hard_surface.md ↔ blender-hard-surface` pair is intentional.

## Workflow

1. Establish object scale and orientation, primary volumes, mating planes, separate parts, cutouts, radii, fabrication cues and which dimensions are known. Check ratios from independent views.
2. Select a construction strategy per region with `references/construction-and-inspection.md`. Start from editable profiles and major transitions. Test a representative difficult junction before repeating a pattern.
3. Inspect the evaluated mesh after each form-changing stage. Resolve slivers, accidental coplanar cuts and shading discontinuities at their source. Keep a recoverable editable version within the allowed scope.
4. Compare source sections and neutral lighting with the intended final mesh and normal map under actual triangulation. Report local deviations and unresolved fabrication assumptions.

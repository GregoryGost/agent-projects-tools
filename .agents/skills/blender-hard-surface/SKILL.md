---
name: blender-hard-surface
description: "Model and review hard-surface parts in Blender 5.2 LTS or 5.3 using recovered sections, editable profiles, booleans, bevels, subdivision and controlled shading."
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

1. Establish object scale and orientation, primary volumes, mating planes, separate parts, cutouts, radii, fabrication cues and which dimensions are known. Check ratios from independent views where available. For reconstruction identify expected gaps, contacts and local sections from the originals first.
2. Use [construction and inspection](references/construction-and-inspection.md) to choose a strategy per region and transfer supported axes, section frames and pattern phase. Start from editable profiles and major transitions. For a reconstructed part, place section controls and verify their projections before repeating a pattern. Test a representative difficult junction.
3. Inspect the evaluated mesh after each form-changing stage. Resolve slivers, accidental coplanar cuts and shading discontinuities at their source. Keep a recoverable editable version within the allowed scope.
4. Trace critical features from footprint through changes of section to termination. Compare adjoining voids and surfaces before and after evaluation, then inspect the final triangulation with its normal map. Report local deviations, unsupported additions and unresolved fabrication assumptions.

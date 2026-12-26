# Blender Hard Surface rules

Apply when `AGENT_PROJECT.md` activates `blender-hard-surface` or when maintaining this source material in the template repository.

## Required skills

Use together with:

- `blender-modeling`.
- `blender-hard-surface`.

Required base rule:

- `.agents/rules/blender_modeling.md`.

The mutual `blender_hard_surface.md ↔ blender-hard-surface` pair is intentional.

## Hard-surface construction

- Identify feature intent, target distance and editable source. Preserve functional baselines and dimensions. Never transfer a render-only bevel, weighted normal, decal or bake into a claimed manufacturing dimension.
- Select direct topology, modifiers, subdivision or a tessellated CAD derivative per region. Retain the authoritative source and its units. Do not prescribe an all-quad mesh, one modifier order or destructive application as a universal requirement.
- Evaluate actual thickness, radii, planar drift and clearances at representative and limiting sections. Check scale, sign, mirrored asymmetry, boolean operands and downstream normal handling. A shading fix cannot close gaps or recover lost curvature.
- Inspect silhouettes, cross-sections, untextured grazing highlights and the actual delivery triangulation. Check topology relative to intentional openings, seams, deformation and export. Verify both sides and repeated details before accepting a pattern.

## Boundaries

Keep Blender mesh editing distinct from native parametric feature history and analytic continuity claims. Use active CAD, mechanical, reconstruction, texturing and engine profiles when relevant. Existing live-session and save restrictions remain in effect.

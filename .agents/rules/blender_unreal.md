# Blender → Unreal Engine rules

Use only for Blender 5.2.x and Unreal Engine 5.9.x within the enabled **Blender → Unreal Engine Profile** in `AGENT_PROJECT.md`. Require the exact `blender_unreal.md + blender-unreal` pair and supported version in that section even with stack or list selection.

## Required skills

- `blender-unreal`
- `blender-core`
- `.agents/rules/blender_core.md`

The mutual dependency between `blender_unreal.md` and `blender-unreal` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Confirm Blender 5.2.x and target UE 5.9.x independently. Identify the actual exporter, format, Unreal importer and preset. Use Blender 5.2.2 LTS and UE 5.9.0 as reference versions only.
- Keep source geometry, authoring rigs and export choices in Blender. UE owns imported assets, skeleton assignment, collision, material instances and runtime settings. Do not rewrite binary packages or change destination settings as an export side effect.
- Apply physical scale and axis conversion once. Check evaluated dimensions and pivots. Never prescribe blanket rotations, scale factors, modifier application or transform baking.
- Preserve intended topology, UV channels, tangent convention, color spaces and material slots. Verify deformation, bone hierarchy, root motion and Shape Keys before destructive operations.
- Limit export to intended objects and files. Protect existing source files and shared skeletons. Validate import and reimport only within authorized scope and distinguish export evidence from UE acceptance.

## Verification

Report Blender, exported-file and Unreal verification separately, including any unavailable destination checks. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently active `blender-modeling`, `blender-materials-texturing`, `blender-rigging-animation` or `blender-mcp` on the source side. Coordinate UE-owned changes with selected `unreal-editor`, `unreal-animation`, `unreal-physics` and `unreal-rendering` profiles.

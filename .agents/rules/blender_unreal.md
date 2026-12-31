# Blender → Unreal Engine rules

Use only for export from Blender 5.2.x LTS or 5.3.x to Unreal Engine 5.9.x within the enabled **Blender → Unreal Engine Profile** in `AGENT_PROJECT.md`. Require the exact `blender_unreal.md + blender-unreal` pair and supported version in that section even with stack or list selection.

## Required skills

- `blender-unreal`
- `blender-core`
- `.agents/rules/blender_core.md`

The mutual dependency between `blender_unreal.md` and `blender-unreal` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Match the exact Blender patch to Blender Core and confirm the target UE 5.9.x patch independently. Identify the actual exporter, format, Unreal importer and preset. Blender 5.2.2 LTS and UE 5.9.0 remain reference builds only.
- Keep source geometry, authoring rigs and export choices in Blender. UE owns imported assets, skeleton assignment, collision, material instances and runtime settings. Do not rewrite binary packages or change destination settings as an export side effect.
- Apply physical scale and axis conversion once. Check evaluated dimensions and pivots. Never prescribe blanket rotations, scale factors, modifier application or transform baking.
- Preserve intended topology, UV channels, tangent convention, color spaces and material slots. Verify deformation, bone hierarchy, root motion and Shape Keys before destructive operations.
- For animated USD, compare the scene rate, exported timing metadata and actual Unreal playback. For glTF, verify the required extensions and importer support against the chosen builds.
- Limit export to intended objects and files. Protect existing source files and shared skeletons. Validate import and reimport only within authorized scope and distinguish export evidence from UE acceptance.

## Machine assemblies and reimport

For machinery verify the measured span, orientation, pivot axes, hierarchy, material bindings and collision representation through the actual UE import and reimport. Distinguish Blender exports from direct CAD ingestion. Keep runtime deformation and physics checks in the selected destination workflow.

## Transfer to the game asset owner

Distinguish Blender source, exchange artifact and Unreal package revisions. An export assignment never grants ownership of engine packages or executable graphs.

## Verification

Report Blender, exported-file and Unreal verification separately, including any unavailable destination checks. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently active `blender-modeling`, `blender-materials-texturing`, `blender-rigging-animation` or `blender-mcp` on the source side. Coordinate UE-owned changes with selected `unreal-editor`, `unreal-animation`, `unreal-physics` and `unreal-rendering` profiles.

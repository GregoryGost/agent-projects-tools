# Unreal Physics rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Physics Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_physics.md + unreal-physics` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-physics`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_physics.md` and `unreal-physics` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Inspect the active component, body, shape, transform, collision mode and both responses. Separate query results, blocking, overlap notification and rigid-body simulation.
- Verify units, mass, center of mass, inertia, constraint frames and motion owner. Treat animation, gameplay movement, replication and solver transforms as separate writers.
- Apply forces, impulses and state changes at the supported simulation boundary. Check game versus physics thread access and lifetime before using asynchronous results.
- Allow for multiple ordered collision callbacks within a frame under sub-stepping. Preserve meaningful transitions. Avoid blanket frame-based suppression or assuming one callback per pair.
- Use evidence before enabling continuous collision detection (CCD), changing global solver settings or increasing substeps. Check cost and behavior across supported frame rates.

## Coupled simulation

Identify which solver supplies each contact impulse and constraint. Keep a custom force model from duplicating engine support or friction. Describe every handoff between physics and presentation in a declared frame and unit system.

## Verification

Verify event order and final motion within the declared tolerance across representative frame intervals. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected `unreal-animation` for physical animation, `unreal-networking` for correction, `unreal-editor` for authored assets and `unreal-performance` for solver cost.

---
name: terrain-simulation
description: "Model surface response, soil deformation, contact forces, persistent tracks and resolution sensitivity."
---

# Terrain Simulation

Apply when the target selects `terrain_simulation.md + terrain-simulation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/terrain_simulation.md`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `terrain_simulation.md ↔ terrain-simulation` pair is intentional.

## Workflow

1. Select a representation for the required observations, from a rigid plane to stateful soil. State which outcomes it cannot predict and what calibration evidence exists.
2. Map contact locations to cells or particles, local normals, stress and force. Reconcile integrated reactions and moments with loads applied to the moving body.
3. Test static indentation, hold, unloading, sliding and a second pass over the same path. Compare recovered depth, retained deformation, shear force and work.
4. Vary resolution, step and grid alignment independently. Check seams, boundaries, overlapping contacts, chunk unload and reload, persistence and reset.
5. Compare the same world-space profiles, drawbar pull and sinkage traces against independent observations. Distinguish physics drift from mesh updates or delayed visual effects.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Give the load and area basis, model limitations, resolution sensitivity, repeat-pass state, integrated reactions and independent evidence for each physical claim.

## Optional coordination

Use independently active `tire-dynamics` for contact assumptions, `unreal-world` for streaming and `game-vfx` for cosmetic effects.

# Terrain Simulation rules

Apply when the target selects `terrain_simulation.md + terrain-simulation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `terrain-simulation`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `terrain_simulation.md ↔ terrain-simulation` pair is intentional.

## Constraints

- Separate visual displacement, collision geometry and physical ground state. State whether the surface is prescribed, compliant, permanently deforming or transporting material. Do not infer soil properties from a texture.
- Document parameters, dimensions, tested moisture, density, loading history and surface preparation where relevant. Identify contact area and the owner of normal and shear response. Avoid adding rigid support on top of a soil reaction for the same contact.
- Define update order, spatial support, unloaded behavior and history lifetime. Enforce only conservation assumptions that belong to the selected model. A compacting height field does not imply volume-preserving transport.

## Acceptance

Give the load and area basis, model limitations, resolution sensitivity, repeat-pass state, integrated reactions and independent evidence for each physical claim.

## Optional coordination

Use independently active `tire-dynamics` for contact assumptions, `unreal-world` for streaming and `game-vfx` for cosmetic effects.

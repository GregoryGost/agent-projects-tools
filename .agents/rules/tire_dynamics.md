# Tire Dynamics rules

Apply when the target selects `tire_dynamics.md + tire-dynamics` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `tire-dynamics`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `tire_dynamics.md ↔ tire-dynamics` pair is intentional.

## Constraints

- Distinguish unloaded, static loaded and effective rolling radii. Identify the measured dimension, state and reference plane. Visual deformation cannot establish physical deflection, contact area or traction.
- Declare the slip convention, reference velocities, forward rotation sign and low-speed or sticking treatment. Use motion relative to the local surface. Avoid division by zero and unexplained sign flips in reverse.
- Identify the owner of normal support and traction. For unilateral nonadhesive contact, reject tensile support and ground traction without contact. State the actual combined-slip law and the validity range of coefficients.

## Acceptance

Report force and moment conventions, load cases, velocity definitions, supported range and separate evidence for vertical compliance, traction and appearance.

## Optional coordination

Coordinate with independently active `terrain-simulation` for deformable contact, `vehicle-dynamics` for applied loads and `unreal-rendering` for visible displacement.

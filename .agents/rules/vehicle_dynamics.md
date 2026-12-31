# Vehicle Dynamics rules

Apply when the target selects `vehicle_dynamics.md + vehicle-dynamics` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `vehicle-dynamics`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `vehicle_dynamics.md ↔ vehicle-dynamics` pair is intentional.

## Constraints

- Specify the vehicle configuration, reference point, coordinate and rotation conventions, mass distribution and inertia frame. Distinguish sprung and unsprung mass and include each mass and external load exactly once.
- Locate every force and torque on a named body. Account for moment arms, suspension motion ratios, travel limits, constraint reactions, gravity, drag and attachment loads as applicable.
- Match model fidelity to the intended maneuver. State low-speed, small-angle, flat-road and equilibrium assumptions explicitly. Do not transfer a quasi-static estimate directly to a transient or airborne state.

## Acceptance

Give the configuration, force and moment residuals about a named point, maneuver traces, comparison bounds and regimes where the approximation fails.

## Optional coordination

Use active `tire-dynamics`, `powertrain-simulation`, `terrain-simulation` or `mechanical-assemblies` for their interfaces. The vehicle profile can use prescribed boundary loads on its own.

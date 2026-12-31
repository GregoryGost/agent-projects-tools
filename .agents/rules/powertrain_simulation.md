# Powertrain Simulation rules

Apply when the target selects `powertrain_simulation.md + powertrain-simulation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `powertrain-simulation`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `powertrain_simulation.md ↔ powertrain-simulation` pair is intentional.

## Constraints

- Declare the positive direction of each shaft and the ratio convention. Convert rotational speed to rad/s for power. Identify whether torques are applied to or delivered by a component.
- Separate steady maps, inertia, stored energy, losses and control limits. Account for bidirectional flow. Applying forward efficiency blindly to reverse flow can create energy.
- Represent clutch engagement, neutral, reverse, shifts, lock states and braking as explicit constraints or documented approximations. Do not prescribe both input and output speeds across a slipping connection.

## Acceptance

Return shaft states, ratio and sign conventions, component and system power balances, transition evidence and unsupported operating states.

## Optional coordination

Use active `vehicle-dynamics` and `tire-dynamics` for coupled road loads. Prescribed shaft loads can isolate drivetrain behavior.

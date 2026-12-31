# Simulation Core rules

Apply when the target selects `simulation_core.md + simulation-core` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `simulation-core`

The mutual `simulation_core.md ↔ simulation-core` pair is intentional.

## Constraints

- Document the system boundary, independent variables, states, algebraic constraints, inputs, outputs, assumptions and excluded regimes. Trace parameters to their source and units. Do not invent missing constants or acceptance limits.
- Declare frame origins, handedness, positive directions, angular units, reference points and clock ownership. Give each state one authoritative update. Distinguish rates, integrated quantities, impulses and discrete events.
- Justify the method and step by time scales, stiffness, constraints, discontinuities, accuracy and cost. A fixed step alone guarantees neither stability nor deterministic replay. Make dropped time, clamping, extrapolation and non-finite states observable.

## Acceptance

Give the update order, units, initial conditions, method, measured error and cost across the tested regime. Identify the first non-finite or nonconvergent step and any unsupported extrapolation.

## Optional coordination

Use independently active `simulation-validation` for credibility studies and `unreal-physics` for Chaos integration. No engine or solver package is implied.

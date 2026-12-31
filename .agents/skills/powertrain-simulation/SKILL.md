---
name: powertrain-simulation
description: "Trace torque, speed, energy and transitions through propulsion, clutches, gearboxes and differentials."
---

# Powertrain Simulation

Apply when the target selects `powertrain_simulation.md + powertrain-simulation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/powertrain_simulation.md`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `powertrain_simulation.md ↔ powertrain-simulation` pair is intentional.

## Workflow

1. Trace mechanical power from source through every active path to loads and auxiliaries. Identify torque limits, map domains, operating states and missing loss data.
2. Resolve gear and final-drive conventions and the side to which inertia is referred. Inspect differential kinematics, torque allocation and wheel constraints independently.
3. Test unloaded run-up, engagement under mismatch, steady drive, coast, shift, stall or cutoff and reverse as applicable. Preserve angular momentum accounting through transitions.
4. Integrate signed input and output powers, losses and stored energy over the same period. Localize unexplained energy first by component, then by transition.
5. Compare speed, delivered torque and event durations with independent data. Separate discrepancies in control logic from those in the mechanical response.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Return shaft states, ratio and sign conventions, component and system power balances, transition evidence and unsupported operating states.

## Optional coordination

Use active `vehicle-dynamics` and `tire-dynamics` for coupled road loads. Prescribed shaft loads can isolate drivetrain behavior.

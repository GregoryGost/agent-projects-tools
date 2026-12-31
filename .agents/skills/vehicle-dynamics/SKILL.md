---
name: vehicle-dynamics
description: "Analyze vehicle forces, axle loads, suspension, steering, braking and coupled motion."
---

# Vehicle Dynamics

Apply when the target selects `vehicle_dynamics.md + vehicle-dynamics` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/vehicle_dynamics.md`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `vehicle_dynamics.md ↔ vehicle-dynamics` pair is intentional.

## Workflow

1. Draw the free-body diagram in a common frame. Identify load paths from ground to wheels, links, axles, chassis and attachments. Inspect initial penetration, sag and reactions.
2. Check static force and moment balance for a known configuration before introducing propulsion. Sweep steering and suspension travel independently and together.
3. Evaluate straight acceleration, coast, braking, left and right turns and a single-wheel disturbance as applicable. Observe lift-off, stops and recovery. Trace the first mismatch by body and time.
4. Compare measured and calculated motion at the same sensor location. Account for rotational motion between the center of mass and an offset sensor.
5. Vary payload, speed, step and input order separately. Distinguish solver, control, kinematic and follower-animation errors.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Give the configuration, force and moment residuals about a named point, maneuver traces, comparison bounds and regimes where the approximation fails.

## Optional coordination

Use active `tire-dynamics`, `powertrain-simulation`, `terrain-simulation` or `mechanical-assemblies` for their interfaces. The vehicle profile can use prescribed boundary loads on its own.

---
name: tire-dynamics
description: "Analyze tire contact, deformation, rolling radius, slip, combined forces and loss of support."
---

# Tire Dynamics

Apply when the target selects `tire_dynamics.md + tire-dynamics` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/tire_dynamics.md`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `tire_dynamics.md ↔ tire-dynamics` pair is intentional.

## Workflow

1. Choose the simplest supported contact representation for the surface and maneuver. Record load, inflation, construction, measurement protocol, units and operating envelope.
2. Compare loading and unloading data. Separate static stiffness, hysteresis, damping, travel limits, bottoming and loss of contact. Identify which properties can be inferred from each test.
3. Construct a contact frame from the local normal and rolling direction. Check velocity at the patch including body rotation, wheel spin and ground velocity. Avoid counting spin twice.
4. Sweep free roll, standstill, acceleration, braking, reverse, lateral and combined slip at several loads. Inspect transition through zero and recontact.
5. Compare vertical reactions, tangential forces, moments, slip power and phase with independent evidence. Inspect rendered deformation and physics separately.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Report force and moment conventions, load cases, velocity definitions, supported range and separate evidence for vertical compliance, traction and appearance.

## Optional coordination

Coordinate with independently active `terrain-simulation` for deformable contact, `vehicle-dynamics` for applied loads and `unreal-rendering` for visible displacement.

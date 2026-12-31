---
name: simulation-core
description: "Define mathematical state, integration, clock ownership, stability and numerical error in simulations."
---

# Simulation Core

Apply when the target selects `simulation_core.md + simulation-core` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/simulation_core.md`

The mutual `simulation_core.md ↔ simulation-core` pair is intentional.

## Workflow

1. Start with the simplest limiting problem that preserves the proposed mechanism. Derive a dimensional check, an equilibrium or analytical trajectory and a balance with external exchanges.
2. Map the update sequence across input sampling, forces, constraints, integration, events and presentation. Specify how coupled systems exchange data and what each timestamp means.
3. Compare explicit, semi-implicit, implicit or adaptive integration as appropriate. For algebraic loops choose a stated coupling or iteration rule. Track residual, iteration cap, convergence failure and recovery.
4. Define startup, pause, catch-up, overload, discontinuities, reset and replay. Consume a one-shot impulse once. Keep interpolated presentation state out of the authoritative update.
5. Measure drift, peak, phase and event timing under step refinement at matched physical times. Vary render cadence separately. Compare against the intended error and cost budgets.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Give the update order, units, initial conditions, method, measured error and cost across the tested regime. Identify the first non-finite or nonconvergent step and any unsupported extrapolation.

## Optional coordination

Use independently active `simulation-validation` for credibility studies and `unreal-physics` for Chaos integration. No engine or solver package is implied.

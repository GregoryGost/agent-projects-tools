---
name: simulation-validation
description: "Verify numerical implementation and validate simulation predictions against independent evidence."
---

# Simulation Validation

Apply when the target selects `simulation_validation.md + simulation-validation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/simulation_validation.md`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `simulation_validation.md ↔ simulation-validation` pair is intentional.

## Workflow

1. Freeze equation and code revisions, build, parameters, units, seed, clocks, input traces and raw outputs. Record provenance, calibration use, uncertainty and observed range per channel.
2. Verify the implementation against a separately derived limiting case, balance, symmetry or reference solution. Include a deliberately discriminating input for sign, units or duplicate updates.
3. Assess time step, spatial resolution and iterative tolerances separately. Match physical times, locations and event definitions. Preserve peaks and transition times as well as aggregate errors.
4. Evaluate predictions on held-out conditions. Inspect signed bias, absolute and relative errors, uncertainty and sensitivity to plausible parameters. Use absolute scales near zero.
5. Classify each claim as supported, contradicted or lacking evidence for the stated use. Explain extrapolation, unresolved discrepancies and the smallest informative next observation.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Return separate verification and validation conclusions per observable, with method, sample identity, uncertainty, residuals, criteria and supported range. Missing validation data limits physical claims.

## Optional coordination

Apply selected subject profiles for model-specific probes. Use independently active test profiles for engine or language harnesses. These sources confer no certification.

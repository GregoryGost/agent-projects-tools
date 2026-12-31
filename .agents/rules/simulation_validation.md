# Simulation Validation rules

Apply when the target selects `simulation_validation.md + simulation-validation` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `simulation-validation`
- `simulation-core`
- `.agents/rules/simulation_core.md`

The mutual `simulation_validation.md ↔ simulation-validation` pair is intentional.

## Constraints

- State what decision the model must support, the quantity of interest, domain and limits before examining outcomes. Distinguish code verification, solution verification and validation against reality.
- Partition parameter fitting and validation by independent origin. Reused data, synthetic trajectories from the same implementation or a matching rendering cannot supply independent physical validation.
- Keep numerical, parameter, measurement and model-form errors distinct. State sampling, filtering and alignment rules. Do not tune a threshold after seeing a failure or infer global accuracy from one mean.

## Acceptance

Return separate verification and validation conclusions per observable, with method, sample identity, uncertainty, residuals, criteria and supported range. Missing validation data limits physical claims.

## Optional coordination

Apply selected subject profiles for model-specific probes. Use independently active test profiles for engine or language harnesses. These sources confer no certification.

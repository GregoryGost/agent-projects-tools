---
name: game-playtesting
description: "Plan and interpret gameplay studies, task observations, comparative sessions and reproducible playtest findings."
---

# Game Playtesting

Apply when the target selects `game_playtesting.md + game-playtesting` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_playtesting.md`

The mutual `game_playtesting.md ↔ game-playtesting` pair is intentional.

## Workflow

1. State the decision that the study should inform. Define observable outcomes, denominators, exclusion criteria and what would change the decision before reviewing results.
2. Specify target experience, input device, familiarity, initial state and build. Choose natural play for discovery or a neutral task for a specific interaction.
3. Pilot the setup only if authorized. Record the intervention rule, task end, partial completion and failed setup separately. Avoid cues that reveal the intended path.
4. Code observations by timestamp and outcome. Separate actions, reported interpretations and analyst hypotheses. Compare independent participants separately from repeated attempts.
5. Return prioritized observations, plausible alternatives and one focused retest per important issue. In a plan-only request deliver the protocol without conducting sessions.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Give the question, protocol, evidence type, build, valid attempt counts, assistance, observed failures and limits on inference. A study plan alone has no outcomes.

## Optional coordination

Use active `game-accessibility` for inclusive task design and `unreal-testing` for automated reproduction. Preserve the distinction between player evidence and automated results.

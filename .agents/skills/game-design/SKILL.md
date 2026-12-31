---
name: game-design
description: "Design and review player decisions, core loops, interacting mechanics, progression and feedback."
---

# Game Design

Apply when the target selects `game_design.md + game-design` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_design.md`

The mutual `game_design.md ↔ game-design` pair is intentional.

## Workflow

1. Express the intended experience as an observable decision under constraints. Identify the first meaningful choice and the information the player has then.
2. Trace goal, cue, available actions, commitment, result, feedback and next goal. Record state before and after a success, denial, interruption and retry.
3. Map short actions to the session objective and lasting progression. Look for positive feedback, recovery mechanisms, dead ends, dominant tactics and unintended bypasses.
4. Test onboarding with the smallest available example. Check when the player can predict the next consequence without a prompt, then vary difficulty and retained progress.
5. Return the smallest change that addresses the evidenced problem and one observation that would disprove the proposed explanation.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Return a decision trace, the observed or predicted failure, affected player group and an explicit success criterion. Separate design judgment from playtest observations.

## Optional coordination

Coordinate with independently active `game-economy` for flows, `game-level-design` for spatial choices and `game-playtesting` for player evidence.

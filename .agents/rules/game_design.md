# Game Design rules

Apply when the target selects `game_design.md + game-design` in `AGENT_PROJECT.md`. Validate activation and dependencies before use.

## Required skills

- `game-design`

The mutual `game_design.md ↔ game-design` pair is intentional.

## Constraints

- Distinguish a requested outcome, a proposed mechanic and the behavior actually observed. Preserve approved genre, controls and difficulty. Do not expand a small feature into a new progression system.
- Identify the authoritative owner, preconditions, cost, result and feedback for each consequential action. State which outcomes persist, which can be reversed and how repeated input is handled.
- Check incentives across interacting systems. A locally useful reward can remove choices elsewhere. Require evidence before claiming that a loop is engaging or fair.

## Acceptance

Return a decision trace, the observed or predicted failure, affected player group and an explicit success criterion. Separate design judgment from playtest observations.

## Optional coordination

Coordinate with independently active `game-economy` for flows, `game-level-design` for spatial choices and `game-playtesting` for player evidence.

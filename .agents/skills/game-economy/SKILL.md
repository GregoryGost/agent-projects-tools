---
name: game-economy
description: "Model game resources, production, prices, progression costs, feedback, inflation and repeatable exploits."
---

# Game Economy

Apply when the target selects `game_economy.md + game-economy` in `AGENT_PROJECT.md`. Validate activation and dependencies before use. Respect the authorized surfaces in `request_routing.md`. Tool availability and profile selection grant no additional permissions.

## Required Dependencies

- `.agents/rules/game_economy.md`

The mutual `game_economy.md ↔ game-economy` pair is intentional.

## Workflow

1. Build a flow table from the actual recipes, rewards and spending rules. Identify who owns reserved stock and when a transaction commits.
2. Compute a ledger per resource from a reproducible start. Reconcile inventory and currency deltas with event records before comparing play styles.
3. Evaluate throughput, bottlenecks, effective return per constrained unit, time to the next goal and failure recovery for early, typical and extreme states.
4. Replay full cycles including buy, convert, sell, cancel, save and resume. Test rounding in split versus bulk transactions and simultaneous claims on the same stock.
5. Vary one assumption at a time, then examine interacting changes. Distinguish more currency in circulation from a sustained change in comparable basket prices.

## Evidence

Use [the worked case and diagnostic checks](references/verification.md) to choose a discriminating check. Use project criteria for acceptance. Label illustrative values and missing measurements explicitly.

Give the baseline, time basis, ledger residuals, bottleneck, affected strategy and reproducible sequence. Explain material gains or mark the balance claim unresolved.

## Optional coordination

Use independently active `game-design` for progression goals and `game-playtesting` for observed choices. A balance model does not require an engine or external economy tool.

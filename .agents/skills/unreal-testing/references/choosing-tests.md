# Choosing a test and its oracle

| Contract | Suitable check when configured | Observable result |
| --- | --- | --- |
| Pure calculation | Low-Level Tests or existing native runner | Boundary values and error paths without a world |
| Engine service or Editor extension | Automation test in the correct context | State, notifications and teardown |
| Gameplay across frames | Functional Test in an isolated level | State transition before a deadline |
| Asset policy | Data Validation | Expected validators run on named assets and dependencies |
| Platform or multiplayer behavior | Packaged run or Gauntlet session | Outcomes observed by each required role |

For a changed component test spawn, activation, deactivation and respawn. Drive time by observed milestones. A timeout should identify the last milestone and pending object. Tear down timers, delegates, actors and temporary data even when a step fails.

Data Validation's command-line path runs C++ validators by default. Check registration and execution for Blueprint or Python policies. A successful commandlet with none of the relevant validators cannot clear the asset.

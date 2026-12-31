---
name: unreal-testing
description: "Use for UE 5.9 Low-Level Tests, Automation, Functional Testing, Data Validation and Gauntlet."
---

# Unreal Testing

Use only for Unreal Engine 5.9.x within the enabled **Unreal Testing Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_testing.md + unreal-testing` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_testing.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_testing.md` and `unreal-testing` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Derive a failure case and expected observable outcome from the requirement. Identify target, test plugins, fixtures and available reports.
2. Select the approved runner and reproduce on a stable snapshot. Use a connected Editor for intended live state or an explicitly configured isolated batch path.
3. Collect per-test results and logs, verify cleanup and run any required broader suite after the focused check.
4. Reconcile expected tests with fresh results, failures, exclusions and outstanding target-specific checks.

## Reproducible gameplay and simulation evidence

Record map, actor configuration, relevant asset and build revisions, seed, input timing and control ownership. Compare raw tick results with a preselected oracle at aligned times. Exercise a reset and ensure prior timers, spawns and state cannot influence the next case.

For an active `simulation-validation` study vary the integration and rendering clocks independently. For `game-playtesting` use a replay to reproduce an observed issue and preserve the original observation separately. Mark unavailable runtime or participant evidence explicitly.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Choosing a test and its oracle](references/choosing-tests.md)
- [Session isolation and evidence](references/reports-and-sessions.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Coordinate with independently selected `cpp-testing` and `unreal-cpp` for native tests, `unreal-build` for packaging, `unreal-networking` for session roles, `unreal-mcp` for connected runs and `unreal-performance` for measurement.

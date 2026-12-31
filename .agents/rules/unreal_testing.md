# Unreal Testing rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Testing Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_testing.md + unreal-testing` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-testing`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_testing.md` and `unreal-testing` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Select the narrowest boundary that can demonstrate the behavior. A C++ unit test cannot prove a Blueprint override, level transition or cooked asset load.
- Use isolated fixtures and controlled initial state. Avoid modifying live maps, production saves, shared accounts or user sessions. Restore task-owned state even on failure.
- Require explicit progress or state conditions and a bounded deadline for latent steps. Check errors, assertions, crashes, timeouts and incomplete participants separately from exit status.
- Check discovery, executed names, expected count or scope, skipped and failed tests against a current report. An expected suite with zero matches provides no pass evidence.
- Keep Editor, standalone, packaged, device and multiplayer claims distinct. Identify validators that actually ran. Preserve logs on failure and stop only processes launched and exclusively owned by this task.

## Reproducible gameplay and simulation evidence

Keep engine assertions, numerical verification, measured physical validity and player observations separate. A scripted success cannot establish discoverability or a perceptual outcome.

## Verification

Reconcile expected tests with fresh results, failures, exclusions and outstanding target-specific checks. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Coordinate with independently selected `cpp-testing` and `unreal-cpp` for native tests, `unreal-build` for packaging, `unreal-networking` for session roles, `unreal-mcp` for connected runs and `unreal-performance` for measurement.

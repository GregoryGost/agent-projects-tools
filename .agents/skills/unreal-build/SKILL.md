---
name: unreal-build
description: "Use for UE 5.9 UBT, UHT, module and plugin rules, BuildGraph, UAT, cooking and packaging."
---

# Unreal Build and Plugins

Use only for Unreal Engine 5.9.x within the enabled **Unreal Build and Plugins Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_build.md + unreal-build` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_build.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_build.md` and `unreal-build` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Resolve the exact target, host engine and SDK from profile, CI and build rules. Trace the affected plugin and module dependency graph.
2. Locate the first failing stage and its original diagnostic. Compare the relevant Editor and non-Editor target rules before changing dependencies.
3. Select an existing approved command or graph node whose inputs, outputs and side effects match the task.
4. Verify affected target and package stages separately, including a non-Editor consumer for runtime changes.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Module boundaries and target diagnostics](references/modules-and-targets.md)
- [Diagnosing cooked builds](references/cook-and-package.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Coordinate with independently active `unreal-cpp` for native code, `csharp-core` for managed build logic, `cpp-cmake` for a separately built CMake component and `unreal-testing` for launch checks.

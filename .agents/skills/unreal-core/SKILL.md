---
name: unreal-core
description: "Use for UE 5.9 project identity, UObject and Actor lifetimes, GC, serialization and asset loading."
---

# Unreal Engine Core

Use only for Unreal Engine 5.9.x within the enabled **Unreal Engine Core Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_core.md + unreal-core` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_core.md` and `unreal-core` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Match the descriptor, engine build, project config, affected consumers and target to the active profile. Separate installed, running and CI evidence.
2. Trace creation, references, serialization and cleanup for the affected object. Identify which state must survive reload, travel or a second PIE session.
3. Select the smallest change and test a counterexample such as an old asset, cancelled load or world replacement.
4. Verify the affected lifecycle and persistence paths on the intended build, including reload or teardown where relevant.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Project identity and object lifetime](references/project-and-lifetimes.md)
- [Asset loading and data migration](references/assets-and-migration.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected `unreal-cpp` for native implementation, `unreal-editor` for package edits, `unreal-gameplay` for play state and `unreal-testing` for engine tests.

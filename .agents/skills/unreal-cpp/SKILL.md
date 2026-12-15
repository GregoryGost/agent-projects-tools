---
name: unreal-cpp
description: "Use for UE 5.9 reflected C++ APIs, UObject pointers, engine containers, delegates and task lifetimes."
---

# Unreal C++

Use only for Unreal Engine 5.9.x within the enabled **Unreal C++ Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_cpp.md + unreal-cpp` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_cpp.md`
- `unreal-build`
- `.agents/rules/unreal_build.md`
- `cpp-20`
- `.agents/rules/cpp_20.md`

The mutual dependency between `unreal_cpp.md` and `unreal-cpp` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Inspect the affected class, generated-code boundary, module, native callers, Blueprint users and compiler context. Resolve any discrepancy with the C++20 profile.
2. Trace who constructs, keeps, observes and releases each object, including asynchronous paths and reinstancing.
3. Check the actual Epic and project conventions and rebuild the smallest affected producer and consuming targets.
4. Verify UHT, compile, link, selected diagnostics and affected reflected callers independently.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Reflection, APIs and data types](references/reflection-and-types.md)
- [Pointer selection and asynchronous work](references/pointers-and-tasks.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Coordinate with independently selected `cpp-style`, `cpp-testing`, `unreal-blueprints` and `unreal-testing` for formatting, native fixtures, graph changes and engine checks.

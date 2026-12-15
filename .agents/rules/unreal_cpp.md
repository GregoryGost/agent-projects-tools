# Unreal C++ rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal C++ Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_cpp.md + unreal-cpp` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-cpp`
- `unreal-build`
- `.agents/rules/unreal_build.md`
- `cpp-20`
- `.agents/rules/cpp_20.md`

The mutual dependency between `unreal_cpp.md` and `unreal-cpp` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Require the independently enabled C++20 Profile and its C++ Core base. Check effective UBT settings for engine and game modules separately. Keep external C++17 consumers compatible.
- Follow project conventions and Epic coding guidance. Preserve naming and layout required by UHT, serialization, exported symbols and Blueprint pins. Avoid mass renames and cosmetic rewrites.
- Use engine creation and GC for UObject types. Never give an ordinary shared or unique pointer ownership of a UObject. Prove the reachability of persistent references and distinguish object lifetime from thread safety.
- Keep dependencies, memory allocation, exceptions and callbacks within their verified ABI and module contracts. Check supported types for reflected containers and function signatures.
- Cancel or invalidate outstanding tasks and release delegate and timer registrations at the owning boundary. Never rely on a lambda capture of a raw owner surviving teardown.
- Treat Live Coding as iteration evidence. Recheck reflected layout, generated code, caches and consumers on the required normal build and fresh load.

## Verification

Verify UHT, compile, link, selected diagnostics and affected reflected callers independently. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Coordinate with independently selected `cpp-style`, `cpp-testing`, `unreal-blueprints` and `unreal-testing` for formatting, native fixtures, graph changes and engine checks.

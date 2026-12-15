# Unreal Build and Plugins rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Build and Plugins Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_build.md + unreal-build` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-build`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_build.md` and `unreal-build` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Use actual target rules, module rules and descriptors. Generated IDE projects are disposable. Keep Public dependencies limited to exposed requirements and check the consuming module.
- Keep Editor-only dependencies out of runtime builds. Check module host type, availability for commandlets, loading phase, plugin dependencies and allowlists separately.
- Separate UHT generation, native compilation, linking, module loading and cooking. Never repair generated headers by hand or mask a missing include with a larger PCH.
- Match prebuilt plugins and libraries to engine build, platform, architecture, toolchain and runtime. Respect the project's staging and third-party ownership policy.
- Inspect UAT or BuildGraph effects before running. Build, cook, stage, package, deploy, launch and publish are distinct operations. Avoid implicit SDK downloads, broad cleanups, signing or deployment.

## Verification

Verify affected target and package stages separately, including a non-Editor consumer for runtime changes. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Coordinate with independently active `unreal-cpp` for native code, `csharp-core` for managed build logic, `cpp-cmake` for a separately built CMake component and `unreal-testing` for launch checks.

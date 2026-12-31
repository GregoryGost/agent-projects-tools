# Unreal Rendering rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Rendering Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_rendering.md + unreal-rendering` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-rendering`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_rendering.md` and `unreal-rendering` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Check support against the selected RHI, shader platform, rendering path and actual device profile. Do not enable costly or experimental features globally to fix one asset.
- Preserve material domains, color-space semantics, tangent basis, masks and instance overrides. Check shader permutations and cooked availability before introducing static switches.
- Separate game, render and GPU lifetimes. Transfer stable data across threads. Declare graph resource reads and writes accurately and respect RDG lifetime and synchronization.
- Account for Nanite representation, lighting scene, shadow path, texture residency and post processing independently. Verify required fallbacks on each claimed target.
- Separate initial shader or PSO preparation from steady-state cost. Avoid hiding stalls by discarding caches or reducing unrelated quality settings.

## Dynamic meshes and effects

Check displaced rendering, conservative bounds, shadows and collision as distinct representations. Evaluate gameplay cues at the supported quality and fallback paths.

## Verification

Compare visual output and frame cost on the affected target, including cooked shader and fallback paths when required. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently active `unreal-cpp` for native rendering code, `unreal-editor` for material asset work, `unreal-build` for cook or PSO packaging and `unreal-performance` for measurement.

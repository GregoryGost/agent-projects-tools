# Unreal World Building rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal World Building Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_world.md + unreal-world` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-world`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_world.md` and `unreal-world` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Respect the existing world structure. Do not convert a map, migrate actors, expand build scope or regenerate a whole world for an isolated edit.
- Separate Editor visibility, loaded cells, active runtime Data Layers and cooked availability. Check spatial settings, streaming sources and references that can cause coupled loading.
- Account for One File Per Actor and external object packages. Preserve shared Level Instance sources and distinguish a source edit from an instance change.
- Separate authored content from generated HLOD and PCG results. Define generation ownership, deterministic inputs where supported, cancellation and cleanup before a rebuild.
- Preserve Large World Coordinates precision through conversions and validate distant locations when relevant. Bound generation and runtime streaming costs on target hardware.

## Traversable streamed worlds

Treat visual terrain, traversable collision, persistent physical state and decorative effects as separate evidence. Preserve the authoritative state of edited terrain across streaming transitions.

## Verification

Compare visible and collision state across the affected boundary, including reload and cooked behavior where required. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently active `unreal-editor` for package changes, `unreal-build` for builders and cook, `unreal-rendering` for visuals, `unreal-mcp` for connected tools and `unreal-performance` for streaming evidence.

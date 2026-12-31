---
name: unreal-world
description: "Use for UE 5.9 World Partition, streaming, Data Layers, HLOD, landscapes, foliage and PCG."
---

# Unreal World Building

Use only for Unreal Engine 5.9.x within the enabled **Unreal World Building Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_world.md + unreal-world` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_world.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_world.md` and `unreal-world` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Resolve map, placement, grid, layers, external packages and source of truth for the affected content.
2. Trace one cell or instance through loading, activation, representation changes, unload and return. Check generated dependencies before changing source data.
3. Compare visible and collision state across the affected boundary, including reload and cooked behavior where required.

## Traversable streamed worlds

Cross a cell boundary at the fastest supported approach with the relevant camera and attachment envelope. Trace when the surface becomes visible, collidable and available to gameplay. Repeat after unload, reverse traversal and restore. Check gaps, duplicate contacts or late interaction prompts.

With `terrain-simulation` active, compare the affected world-space samples and history before and after streaming. With `game-level-design` active, verify route cues and recovery in the loaded world, including the lowest supported representation.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Streaming and representation changes](references/streaming.md)
- [Procedural generation, terrain and rebuilds](references/generation.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently active `unreal-editor` for package changes, `unreal-build` for builders and cook, `unreal-rendering` for visuals, `unreal-mcp` for connected tools and `unreal-performance` for streaming evidence.

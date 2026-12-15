---
name: unreal-blueprints
description: "Use for UE 5.9 Blueprint graphs, C++ exposure, compilation, graph diffs and revision-aware DSL edits."
---

# Unreal Blueprints

Use only for Unreal Engine 5.9.x within the enabled **Unreal Blueprints Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_blueprints.md + unreal-blueprints` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_blueprints.md`
- `unreal-editor`
- `.agents/rules/unreal_editor.md`

The mutual dependency between `unreal_blueprints.md` and `unreal-blueprints` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Read the relevant graph, its callers and affected native or inherited declarations. Trace execution and data independently.
2. Choose a small change that preserves public pins and existing defaults. Check graph context, pending latent work and allowed editor state.
3. For Graph DSL read [the editing procedure](references/graph-dsl.md) first. Use a scoped editing path, check for concurrent changes and compare links, defaults and inherited behavior.
4. Compile affected Blueprints and consumers, inspect warnings and verify the requested behavior and persistence separately.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Graph design and C++ boundaries](references/graph-design.md)
- [Editing with the experimental Blueprint Graph DSL](references/graph-dsl.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Coordinate with independently active `unreal-cpp` for native declarations, `unreal-mcp` for connected tools and `unreal-testing` for repeatable scenarios.

---
name: unreal-editor
description: "Use for UE 5.9 Editor tooling, binary assets, import, Undo, Python and package persistence."
---

# Unreal Editor

Use only for Unreal Engine 5.9.x within the enabled **Unreal Editor Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_editor.md + unreal-editor` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_editor.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_editor.md` and `unreal-editor` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Inspect the live target and on-disk evidence, including unsaved edits and which package owns each object.
2. Choose a supported Editor subsystem, utility, script or commandlet and check its actual write, transaction and save behavior before use.
3. Compare the resulting package set and dependency graph with the intended change. Stop on unexpected writes or conflicting user work.
4. Confirm the requested in-memory or persisted result, including targeted reload and visual checks where applicable.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Package operations and undo](references/packages-and-undo.md)
- [Editor automation and reimport](references/automation-and-import.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use `unreal-mcp`, `python-core`, `unreal-world`, `unreal-blueprints` or `blender-unreal` only when independently active for their respective tool, code, world, graph or source-export work.

# Unreal Editor rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Editor Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_editor.md + unreal-editor` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-editor`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_editor.md` and `unreal-editor` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Record the intended session, map, selection, affected packages and pre-existing unsaved work. Never discard changes, switch maps, run Save All or open a competing writer as a recovery shortcut.
- Manage `.uasset` and `.umap` through supported Editor APIs. Avoid direct byte edits and filesystem moves, copies or deletions. Consider referencers, external actor packages and source-control ownership.
- Check transactions, property notifications, dirty state, saving and source-control operations independently. Do not promise Undo for a tool without a verified transaction contract.
- Bound import, overwrite, redirector cleanup and bulk saves to approved packages. A checkout, submit, remote operation or client reconfiguration needs its own authorized scope.
- Keep authoring utilities, Editor subsystems and embedded Python on the Editor side. Release task-owned windows, callbacks, temporary assets and background jobs. Preserve shared sessions.

## Assembling a game object

When delegating under `game-content`, keep component data and asset bindings distinct from executable Blueprint logic under `software`. Verify edit scope at the property level before sharing a package.

## Verification

Confirm the requested in-memory or persisted result, including targeted reload and visual checks where applicable. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use `unreal-mcp`, `python-core`, `unreal-world`, `unreal-blueprints` or `blender-unreal` only when independently active for their respective tool, code, world, graph or source-export work.

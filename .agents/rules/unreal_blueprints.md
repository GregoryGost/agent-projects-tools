# Unreal Blueprints rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Blueprints Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_blueprints.md + unreal-blueprints` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-blueprints`
- `unreal-editor`
- `.agents/rules/unreal_editor.md`

The mutual dependency between `unreal_blueprints.md` and `unreal-blueprints` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Inspect the real graph or a verified export. Identify parent, interfaces, overrides, data defaults and dependent assets. Report unavailable graph evidence instead of inferring behavior from a filename or screenshot.
- Preserve pin types, defaults, execution order, latent completion, event bindings and public node contracts. Consider derived and placed overrides before changing native exposure.
- Keep construction repeatable and safe in the Editor. Prefer events for discrete changes and profile expensive graphs before recommending migration to C++.
- Confirm Graph DSL support, exact grammar and selected scope before writing. Bind `Edit` to the latest revision for its asset and scope. For `Write`, verify exclusive access and compare a fresh read with the reviewed input before applying a document. Stop on unresolved conflicts. Never widen a rejected edit into an overwrite or manipulate binary packages as text.
- Distinguish applied graph edits, compile result, saved packages and runtime behavior. Preserve unrelated layout, comments and user edits.

## Verification

Compile affected Blueprints and consumers, inspect warnings and verify the requested behavior and persistence separately. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Coordinate with independently active `unreal-cpp` for native declarations, `unreal-mcp` for connected tools and `unreal-testing` for repeatable scenarios.

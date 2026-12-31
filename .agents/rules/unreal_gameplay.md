# Unreal Gameplay rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Gameplay Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_gameplay.md + unreal-gameplay` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-gameplay`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_gameplay.md` and `unreal-gameplay` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Choose the smallest owner with the required lifetime and visibility. Keep shared rules, replicated facts, local preferences and pawn-specific state separate.
- Keep server-only decisions off client-only paths. A GameInstance spans map changes in one process context and provides no automatic network synchronization.
- Pair input mappings, timers and event subscriptions with the owner and the corresponding exit path. Handle possession changes and local multiplayer explicitly.
- Use Tick for genuinely continuous work. Establish a timing or ordering need before replacing events or adding polling. Avoid rebuilding persistent state in construction scripts.
- Save stable identifiers and versioned values. Preserve existing slots, respect platform identity and handle pending, missing, incompatible and failed saves.

## Mechanic and feedback ownership

Keep executable Blueprint behavior in `software`. Trace the authoritative action, presentation cue and persistent result separately, especially when an engine asset supplies defaults.

## Verification

Exercise the relevant spawn, replacement or restore transition, checking for duplicate input, stale state and missed events. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

With independent selection, use `unreal-networking` for replication, `unreal-gas` for abilities, `unreal-ui` for focus and `unreal-blueprints` or `unreal-cpp` for implementation.

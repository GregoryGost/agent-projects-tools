# Unreal Gameplay Ability System rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Gameplay Ability System Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_gas.md + unreal-gas` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-gas`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_gas.md` and `unreal-gas` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Distinguish the ASC owner from the current avatar. Initialize their relationship when valid, refresh after possession changes and avoid duplicate grants or bindings.
- Select instancing and network execution policies from the actual ability. Keep mutable activation state out of shared defaults. Respect the project's grant and removal authority.
- Handle failed activation, commit failure, cancellation, normal completion and avatar loss. End a running ability through the appropriate supported path exactly once and release tasks and listeners.
- Check cost, cooldown, stacking, expiration, immunity, tag requirements and attribute invariants. Separate Gameplay Cues from authoritative state changes.
- For networked abilities verify prediction support per operation, server rejection and correction. Prediction must not permanently duplicate costs, effects or one-shot feedback.

## Verification

Verify final attributes, effects, tags, cooldowns and cleanup on each participating role. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently active `unreal-networking` for replicated flows, `unreal-cpp` for native Attribute Sets and calculations, `unreal-blueprints` for ability graphs and `unreal-animation` for montage tasks.

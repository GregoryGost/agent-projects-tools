# Unreal Networking rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Networking Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_networking.md + unreal-networking` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-networking`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_networking.md` and `unreal-networking` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Identify server authority, local control and owning connection separately for each operation. Verify RPC direction, recipient and ownership at call time. Validate requested state changes on the authority.
- Use durable replicated state for information a later observer needs. An RPC is a transient call. Do not rely on every intermediate property change or on cross-object delivery order.
- Use the selected replication system. Iris is opt-in and experimental in this release line. Avoid silent driver or Replication Graph changes and verify system-specific support.
- Account for actor, component and subobject registration, relevancy, dormancy and priority. Do not use reliable per-frame RPCs to compensate for a missing state model.
- Respect existing movement prediction and correction paths. Bound test emulation and restore only the settings changed by this task.

## Verification

Verify authoritative results and client convergence under the selected delay, loss and reconnect cases. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected `unreal-gas` for predicted abilities, `unreal-physics` for simulated movement, `unreal-testing` for orchestration and `network-core` for actual transport work.

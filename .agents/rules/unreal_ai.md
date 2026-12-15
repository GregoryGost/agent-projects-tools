# Unreal AI rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal AI Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_ai.md + unreal-ai` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-ai`
- `unreal-gameplay`
- `.agents/rules/unreal_gameplay.md`

The mutual dependency between `unreal_ai.md` and `unreal-ai` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Identify the actual decision owner and state lifetime. Keep per-agent mutable state separate from shared assets, node definitions and shared Mass data.
- Prefer event-driven reevaluation where appropriate. Bound perception, EQS queries and path requests by measured need. Never replace the selected AI architecture to solve a local decision bug.
- Define success, failure, abort, timeout and owner-loss paths for every long-running task. Discard stale asynchronous results and release claimed resources.
- Check perception, candidate filtering, navigation reachability and movement completion separately. A chosen target can become invalid before the move finishes.
- Verify authority, debug the decision at the first incorrect transition and keep diagnostics bounded at the expected agent count.

## Verification

Verify normal completion and interruption with a missing target, unreachable path or contested resource. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use `unreal-world`, `unreal-networking`, `unreal-animation` and `unreal-performance` only if independently active for streamed navigation, replication, movement presentation or population costs.

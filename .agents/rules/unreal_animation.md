# Unreal Animation rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Animation Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_animation.md + unreal-animation` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-animation`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_animation.md` and `unreal-animation` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Identify the actual animation runtime. Treat UE 5.9 Unreal Animation Framework (UAF) as experimental. Preserve the project's established graph and assets unless migration is requested.
- Keep skeleton, reference pose, spaces, curve and morph target contracts consistent. Check shared skeleton consumers before reimport or retargeting.
- Verify who applies root movement and how pose updates, montage interruptions, Notify events and state transitions interact. Avoid applying displacement twice.
- Restrict worker evaluation to supported thread-safe data access. Check update versus evaluation timing and animation instance replacement during mesh changes.
- Validate visible motion and gameplay timing with actual compression, LOD and update policy. Do not infer runtime results solely from a preview pose.

## Animation driven by simulation

Declare which system owns each simulated transform and which pose is presentation-only. Avoid applying parent motion, root motion or wheel travel a second time.

## Verification

Compare representative transitions, interruptions and contacts in motion on the target rig and relevant LODs. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Coordinate with independently active `unreal-blueprints` for graph authoring, `unreal-networking` for movement correction, `unreal-performance` for evaluation cost and `blender-unreal` for source export.

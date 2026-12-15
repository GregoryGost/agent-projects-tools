# Unreal Engine Core rules

Use only for Unreal Engine 5.9.x within the enabled **Unreal Engine Core Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_core.md + unreal-core` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-core`

The mutual dependency between `unreal_core.md` and `unreal-core` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Confirm engine root, exact 5.9 patch and relevant plugin versions. Reconcile descriptors, build metadata, active Editor and CI. A source build association can be a GUID. Never switch engine associations or convert assets as incidental setup.
- Separate a class default object (CDO), archetype, placed instance, spawned instance and PIE duplicate. Constructor defaults must be safe before any gameplay world exists.
- Assign every callback, timer, async load and cached reference to an owner with a teardown path. Check world and session identity as well as object validity before publishing delayed results.
- Preserve reflected names, defaults, serialized data and soft paths. Estimate the affected packages and prove migration against existing content before changing a persisted contract.
- Respect the actual config hierarchy. Keep generated caches, per-user state and project defaults distinct. Avoid global state that mixes PIE worlds or persists transient state into assets.
- Reuse diagnostic categories and log significant transitions with enough context to identify the object and world. Avoid per-frame logging, private data and unrequested telemetry.

## Verification

Verify the affected lifecycle and persistence paths on the intended build, including reload or teardown where relevant. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected `unreal-cpp` for native implementation, `unreal-editor` for package edits, `unreal-gameplay` for play state and `unreal-testing` for engine tests.

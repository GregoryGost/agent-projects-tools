# Blender core rules

Apply this rule only when `AGENT_PROJECT.md` declares the `blender-core` profile active, or when this source artifact is maintained directly in the template repository.

The portable profile covers Blender `5.2.x` LTS and `5.3.x`. Use the line selected by the project. The existing `5.2.2 LTS` baseline applies only to its own line. Other lines need separate verification or a profile update.

## Required skills

Use together with:

- `blender-core`.

The mutual `blender_core.md ↔ blender-core` pair is intentional; both artifacts must be active independently through the project profile.

## Source of truth

Before changing Blender data or authoring behavior:

1. Read `AGENT_PROJECT.md`.
2. Resolve the project's Blender Core version and exact active rule/skill pair. Check the actual patch in the intended process with `bpy.app.version` or `bpy.app.version_string`. Respect exact pins. Report conflicting versions and stop affected changes until resolved.
3. Inspect the affected `.blend`, scene, collections, object/data relationships, modes, modifiers, linked data, unit settings, animation state, and project naming/storage policy.
4. Inspect the running API and use the matching minor version of the manual and Python API. Verify version-sensitive RNA properties, operators, add-ons and exporter options before using them. A release number alone cannot confirm a feature is available.
5. Apply the active specialist Blender overlays only when the task touches their area.

## Choosing where Python runs

Use `bpy` in the process that owns the requested state. Follow `request_routing.md` for the actual effects of scripts, file loads, exports and saves. Respect the execution policy in `AGENT_PROJECT.md`. When unspecified, use the existing project workflow and the requested target. Resolve ambiguity before writing.

- **Current Editor.** For a live selection, unsaved edits or UI state, work in the identified session. Use the official `blender-mcp` integration when active and permitted. If access fails, report the gap. Never silently substitute a disk copy or another process.
- **Disk or new output.** For a saved input, new asset, batch or CI job, use the selected Blender executable with embedded Python in background mode when the operation supports it. This works independently of MCP. Avoid competing writes to a file open in the Editor.
- **Standalone module.** Use a separate `bpy` installation only for an explicitly selected external Python integration. It has its own Blender state. The Editor and Blender CLI already provide `bpy`. Never install packages or reconfigure Blender as a side effect.

## Data-block ownership

- Treat Object and Object Data as separate contracts. An Object owns transform/state and references Mesh, Curve, Armature, Camera, Light, and other data-blocks.
- Check data-block user counts before mutation. Editing shared mesh/material/armature data can affect multiple Objects.
- Link newly created Objects to an intended Collection explicitly when using the data API.
- Do not assume deleting an Object deletes its referenced data-blocks or that zero-user data is immediately removed.
- Preserve linked/library-owned data unless the task explicitly authorizes making data local or otherwise changing library relationships.
- Resolve names from returned references after creation; do not depend on Blender's automatic `.001` collision suffix.
- Resolve each ID by type, source library and verified identity. The order of `bpy.data.all_ids` changed in 5.3 and is unspecified.

## Context, modes, and operators

- Active Object and selection are distinct. Establish both explicitly before context-sensitive operators.
- Confirm Object/Edit/Sculpt/Pose or other required mode before an operator. Do not assume the user's current mode is suitable.
- Use `bpy.context.temp_override(...)` when an operator requires a specific window, area, region, scene, view layer, or active object and an explicit override is safer than disturbing unrelated UI state.
- Prefer a Blender operator when the operation is naturally defined as an operator and its context/Undo semantics are useful.
- Prefer direct data APIs for precise structural or batch edits where operator selection/mode/UI side effects are unnecessary.
- Do not call an operator merely because an equivalent UI action exists; verify its `poll()` requirements and resulting side effects.

## Mesh editing

- For Object Mode mesh manipulation, use the Mesh/BMesh workflow appropriate to the operation and update the Mesh after writes.
- In Edit Mode, use `bmesh.from_edit_mesh()` and flush changes with `bmesh.update_edit_mesh()`; do not treat Edit Mode mesh state as an ordinary detached Mesh copy.
- Keep topology-changing operations aware of dependent UVs, vertex groups, shape keys, skinning, custom attributes, and project asset contracts.

## Transforms and evaluated data

- Distinguish local, parent-relative, object-space, and world-space data.
- Use matrices for world-space reads/writes when parenting or non-trivial transforms make separate location/rotation/scale reasoning ambiguous.
- Check `rotation_mode` before writing Euler, quaternion, or axis-angle rotation data.
- Do not apply transforms mechanically. Applying scale/rotation/origin changes can affect modifiers, rigs, constraints, animation, physics, shape keys, and export behavior.
- Use the evaluated dependency graph when the task requires modifier/evaluated geometry or other computed state; do not mistake source mesh data for evaluated output.
- Refresh/update the relevant data before validating computed properties after mutations.

## Threading and lifetime

- Treat Blender API access as main-thread/editor-owned unless Blender explicitly documents another boundary.
- Do not keep background Python threads that call Blender APIs after the originating script/tool has returned.
- Keep callbacks, handlers, timers, temporary data, and subscriptions bounded and clean them up when the task creates them.

## Undo, saving, and persistence

- Preserve Blender Undo semantics for user-facing mutations. Operators that intentionally mutate data should participate in Undo according to Blender's operator contract.
- Do not create arbitrary extra Undo steps after every low-level assignment. Group one logical agent operation into a reviewable bounded change when practical.
- Inspect whether the current file is saved and whether it has unsaved changes before overwriting or saving.
- Compare the file format and intended reader versions before any cross-version save. Protect the original when compatibility is uncertain. A newer file opened in an older Editor can lose data on save.
- In 5.3, check whether a Blender Project supplies path variables, asset libraries or color settings. Resolve actual output paths and linked data before saving. Project detection does not authorize creating or editing `.blender_project`.
- Save only when the task/workflow requires persistence, and never invent a path for an unsaved `.blend`.
- Do not reset preferences, factory state, workspaces, scenes, or user configuration as a shortcut.

## Optional coordination

- `blender-modeling` for mesh/topology/UV/modifier authoring.
- `blender-materials-texturing` for materials, images, baking, and texture workflows.
- `blender-rigging-animation` for armatures, skinning, Actions, NLA, and deformation animation.
- `blender-mcp` for official Blender Lab MCP automation.
- `blender-unity` for Blender-to-Unity asset preparation.
- `blender-unreal` for Blender-to-Unreal Engine asset preparation.
- `python-core` only when ordinary project Python outside Blender's embedded runtime is actually in scope.

## Measured geometry and session identity

For quantitative work identify the exact live or saved revision, view layer, frame, evaluated object and occurrence transform. Use explicit physical units. Compare the intended geometry in the correct frame. Report unresolved dependency, visibility, procedural or instance coverage. Never silently replace unsaved Editor state with a background read.

## Review checklist

- [ ] The actual 5.2 LTS or 5.3 patch and execution target match the project and the requested state.
- [ ] Object/data-block ownership and shared users were checked before mutation.
- [ ] Context, selection, active object, mode, and operator requirements are explicit.
- [ ] Mesh editing uses the correct Object/Edit Mode API.
- [ ] Transform and evaluated-data spaces are not conflated.
- [ ] Blender API calls remain within a safe lifetime/thread boundary.
- [ ] Undo and save behavior are intentional and bounded.
- [ ] Editor and CLI work used embedded Python. Background jobs completed and the expected result was checked.

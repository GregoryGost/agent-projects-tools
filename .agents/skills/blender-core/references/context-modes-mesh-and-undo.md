# Context, Modes, Mesh Editing, And Undo

## Context-sensitive operators

Many `bpy.ops` calls depend on current mode, active Object, selection, View Layer, and sometimes window/area/region.

Before an operator:

1. inspect current mode;
2. establish the intended active Object;
3. establish the intended selection;
4. verify the operator's `poll()` requirements;
5. use `bpy.context.temp_override(...)` when a specific UI/context member is required.

Do not permanently switch unrelated user workspace/area state merely to satisfy an operator if an explicit override is available.

## Operators versus data API

Use operators when the operation is naturally a Blender action and its context/Undo behavior is useful.

Use direct data APIs when:

- creating or editing many data-blocks deterministically;
- selection/mode side effects add no value;
- the data contract is clearer than the UI operator contract.

For large numeric edits, check whether the RNA collection supports `foreach_get` and `foreach_set`. For Object Mode vertex coordinates, allocate a flat float buffer of length `3 * len(mesh.vertices)`. Read with `mesh.vertices.foreach_get("co", coords)`, transform only intended entries, then write once with `mesh.vertices.foreach_set("co", coords)` and update the mesh. Keep the vertex order and count fixed during the operation. Check a sample and bounds after the write. Avoid one operator and dependency graph evaluation per vertex.

## BMesh

In Object Mode the script owns the new BMesh. For a verified editable `mesh`, release it even when the edit fails.

```python
import bmesh

bm = bmesh.new()
try:
    bm.from_mesh(mesh)
    # Apply and validate the intended edit before committing it.
    bm.to_mesh(mesh)
    mesh.update()
finally:
    bm.free()
```

In Edit Mode Blender owns the live BMesh. Check the target belongs to the current edit session. Never free that borrowed BMesh.

```python
import bmesh

bm = bmesh.from_edit_mesh(mesh)
# mutate bm
bmesh.update_edit_mesh(mesh)
```

After topology changes, rebuild a sequence's lookup table with `ensure_lookup_table()` before integer subscripting. Use `index_update()` if consuming element indices. Recheck selection consistency and custom data. Use a destructive edit-mesh update when adding or removing geometry. A live edit can be partial on failure, so inspect it before retrying.

## Undo

An operator that mutates Blender data should participate in Blender Undo according to its operator definition.

For agent-generated low-level data edits:

- keep a single logical operation bounded;
- avoid artificial undo pushes after every assignment;
- prefer a project/tool-owned operator wrapper when a complex recurring mutation needs reliable one-step Undo.

After mutation, verify the actual resulting state rather than assuming Undo configuration implies success.

Blender 5.3 can mix global and editor-specific Undo steps while in Edit Mode. Avoid global Undo as an automatic recovery strategy. Reacquire RNA references after Undo, file loads or mode changes that rebuild data.

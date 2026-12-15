# Files, Transforms, And Evaluation

## File state

Before saving, inspect:

- `bpy.data.filepath`;
- `bpy.data.is_saved` and `bpy.data.is_dirty`, plus dirty external images separately;
- `bpy.data.version` for a loaded file and the versions that must read the result;
- target path ownership.

Do not invent an output path for an unsaved file.

Do not call save/save-as as an incidental final line in every script. Persistence is a separate side effect.

The third component of a file format version is a file subversion. Use `bpy.app.version` for the runtime patch. Opening a newer file in an older Editor can drop features. Avoid automatic overwrites in either direction when the project still relies on an earlier reader. If authorized, save a separate copy and verify the required features with that reader.

## Blender Projects and linked data in 5.3

A valid `.blender_project` directory defines an optional Blender Project. Opening a file under its root can load project libraries and an OpenColorIO configuration. Check the actual Blender root separately from the Git root and the current blend-file directory. Resolve `{project_root}` and custom variables only in fields that support path templates. Confirm the effective destination after relocation or Save As. Preserve ordinary standalone file workflows.

Only directly linked packed IDs are written to the current file in 5.3. Check direct and indirect dependencies, including any external libraries needed after delivery. Distinguish linked packed data-blocks from packed image files. When portability matters, verify the saved result in the intended environment.

## Coordinate spaces

Keep these distinct:

- mesh vertex coordinates: Object space;
- Object location/rotation/scale: local/parent-relative transform state;
- `matrix_world`: world transform;
- evaluated object/mesh: result after dependencies/modifiers.

For parented objects, use matrices instead of manually composing location/rotation/scale when world-space correctness matters.

Check `rotation_mode` before writing rotation properties.

With `mathutils`, use `obj.matrix_world @ local_point` for a 3D position. For a direction use the linear part without translation. For a normal under non-uniform scale use the normalized inverse-transpose result and verify winding under reflections. Detect singular transforms before inversion. Copy wrapped vectors or matrices when retaining a snapshot. For animation preserve quaternion continuity or use compatible Euler angles in the intended rotation order.

## Applying transforms

Applying scale/rotation changes where transform information lives. It may affect:

- modifiers;
- constraints;
- armatures;
- children;
- animation;
- physics;
- export results.

Apply only when required by the asset/tool contract.

## Evaluated dependency graph

Source mesh data is not the same as the evaluated result when modifiers, Geometry Nodes, armatures, or other dependencies are active.

When measuring/export-validating final geometry, obtain the evaluated object through the dependency graph and inspect the evaluated mesh/result.

For a verified mesh object `obj` in the intended view layer, measure the evaluated mesh and release the temporary result on the same owner.

```python
import bpy

depsgraph = bpy.context.evaluated_depsgraph_get()
evaluated = obj.evaluated_get(depsgraph)
temporary = evaluated.to_mesh()
if temporary is None:
    raise RuntimeError("No evaluated mesh")
try:
    vertex_count = len(temporary.vertices)
finally:
    evaluated.to_mesh_clear()
```

Use `preserve_all_data_layers=True` with the dependency graph when UV or attribute validation needs every layer. Check instances separately. Reacquire evaluated data after frame changes or graph updates. Never attach temporary meshes to persistent objects.

## Units

Do not assume project units. Inspect `scene.unit_settings`.

For target-engine overlays, translate the project's physical-scale policy into Blender dimensions and export/import settings rather than hiding scale differences in arbitrary Object scale values.

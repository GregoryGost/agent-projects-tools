# Running Blender Python

## Identify the target before touching data

Read the selected execution policy, input and permitted outputs. Confirm where the current data lives. Record the runtime patch, file identity, scene, view layer, frame and mode as relevant. An unsaved session can have an empty path. A path alone cannot distinguish two Editors.

| Requested state | Execution | Evidence to collect |
|---|---|---|
| Current scene, unsaved edits, selection or viewport | Embedded Python in the intended Editor, through the official MCP when active | Confirm the connected session, inspect the target before and after, use a viewport capture if appearance matters |
| Saved input, generated asset, batch conversion or CI | Blender executable with embedded Python in background mode | Verify the binary, input revision, script, output ownership, process result and asset contents |
| Application that embeds Blender in its own Python interpreter | Project-selected standalone `bpy` module | Check interpreter and module compatibility, actual `bpy.app.version` and available add-ons |

A new process has separate state. If the task needs live changes and that session is unavailable, preserve the user's work and report what cannot be checked. Never reopen the source in a second process to recover a failed live mutation. Standalone `bpy` normally starts with the default scene and ignores user startup preferences. Check required exporters independently in each process.

## Direct CLI without MCP

Resolve the approved executable and check its version against the project before loading an input. Inspect the script and its effects. Use absolute paths for the input, script and outputs so a launcher with a different working directory cannot redirect the job. Replace these illustrative paths with approved ones for the current host.

```sh
blender --background --disable-autoexec --python-exit-code 1 "/project/assets/input.blend" --python "/project/scripts/check.py"
```

Blender processes arguments in order. Set the exception exit code before the script and load the input before inspecting it. For creation omit the input and account for startup data. Use explicit destinations for saves, renders and exports. Do not rely on an implicit save at exit.

`--disable-autoexec` limits automatic scripts and Python drivers in the file. The command still runs the supplied script. If evaluation depends on blocked drivers, report the limitation and use only a project-approved trusted workflow. Background jobs lack interactive areas and regions. Choose a data API or report when a UI operation is essential.

For example, this read-only probe reports the runtime and scene. It makes no claim about asset validity.

```python
import json
import bpy

if bpy.app.version[:2] not in {(5, 2), (5, 3)}:
    raise RuntimeError(f"Unsupported Blender build {bpy.app.version_string}")
print(json.dumps({
    "version": bpy.app.version_string,
    "background": bpy.app.background,
    "file": bpy.data.filepath,
    "scene": bpy.context.scene.name,
    "objects": len(bpy.context.scene.objects),
}))
```

Compare the report with the specific project pin and target before any write. For automation raise on failed checks, missing input, cancellation or unexpected output. Check both exit status and fresh evidence from this run. An old file at the expected path can survive a failed export. On interruption verify termination of task-owned jobs, preserve diagnostics and leave shared Editors and servers running.

## Inspect RNA before choosing an operation

- For data, inspect `obj.bl_rna.properties` and the current value on the actual owner. Check type, array dimensions, enum identifiers, editability and linked or overridden ownership. Dynamic choices can depend on context and loaded data.
- For an operator, resolve its registration and inspect `op.get_rna_type().properties`. For example, check the installed FBX operator's keys before applying a preset. Distinguish missing registration from an invalid keyword or an unsuitable context. Never enable an add-on incidentally.
- Check `poll()` inside the intended context. Use explicit arguments for unattended work. Check the returned status and resulting data. `CANCELLED` or a still-modal operation cannot establish completion.
- Check version-dependent features in the actual build. For example, Blender 5.3 adds a color-space `interop_id`. When running on 5.2 use the configured color-space names and validate their meaning.

## Match validation to the task

Check the affected data in the correct scene and frame. For geometry compare evaluated dimensions, topology, normals and UVs. For materials check image roles, paths and node links. For animation check Action and Slot, frame rate, range and representative deformation. For interchange report the source, artifact and destination import separately. State which checks were unavailable.

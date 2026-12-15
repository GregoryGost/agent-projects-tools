# Live Editor, Code Execution, And Security

## Architecture

```text
MCP client
  ⇅ stdio
blender-mcp
  ⇅ local TCP socket
Blender MCP add-on
  ↓
Blender / bpy
```

The add-on and MCP server are separate components.

Default upstream bridge settings use a local host and port 9876. Keep project/client configuration consistent with the add-on.

## Live session

Before a mutating request:

- identify current blend-file path/save state;
- identify Scene/Collection/Object target;
- inspect active selection/mode when operators may be used.

If the intended file is already open, keep using that live process unless the workflow explicitly calls for background processing.

## execute_blender_code

The code runs in Blender's Python environment with `bpy` access. Respect the project's execution policy before sending code. Treat each request as self-contained. Scene changes can persist between calls even if Python names do not. If a call times out, inspect actual state before deciding whether a retry is safe.

After identifying a unique local object in the intended scene, this example returns its name. Replace the illustrative name with the verified one.

```python
import bpy

matches = [obj for obj in bpy.context.scene.objects
           if obj.name == "VerifiedName" and obj.library is None]
if len(matches) != 1:
    raise RuntimeError("Expected one local object in the active scene")
result = {"object": matches[0].name, "version": bpy.app.version_string}
```

Return JSON-friendly structured evidence.

Avoid scripts that inspect arbitrary user files/environment, make unrelated network calls, start subprocesses, change preferences/startup files, save/overwrite unrelated files, or combine unrelated large authoring steps.

## Weak sandbox

Upstream names the guard `WeakSandboxForLLM` and explicitly documents that it is not a real sandbox.

It blocks only a small set of operations such as some preference/factory-reset/quit paths. It does not create a security boundary.

Treat code execution as trusted local code with the permissions of Blender.

## UI state

Dedicated navigation tools may change workspace/focus/visibility.

If UI mutation is only incidental:

- snapshot relevant state when practical;
- perform the operation;
- restore it.

If UI state is the requested result, leave the intentional change.

## Background CLI

`*_for_cli` launches a separate background job. Check how the selected implementation prepares its input. A synchronized copy can include unsaved edits, while the named disk file may be older. Confirm which revision the job actually used. Do not infer this from the tool suffix, a matching path or the live Editor's version.

Use it for deliberate batch work. When the task specifically targets a saved revision, direct Blender CLI can read that revision independently under the project's execution policy. Neither route may replace a failed live mutation or bypass code restrictions.

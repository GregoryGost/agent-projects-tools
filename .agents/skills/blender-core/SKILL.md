---
name: blender-core
description: "Use for Blender 5.2 LTS and 5.3 Python automation, bpy, RNA, BMesh, mathutils, evaluated data, Editor state and background CLI workflows."
---

# Blender Core

Use for Blender `5.2.x` LTS or `5.3.x`. Respect the selected project line, exact pins and the actual runtime. A reference build such as `5.2.2 LTS` does not establish a different build's behavior.

## Required Dependencies

Required rules:

- `.agents/rules/blender_core.md`.

The mutual `blender_core.md ↔ blender-core` pair is intentional; both artifacts must be active independently through the project profile.

## Workflow

1. Read `AGENT_PROJECT.md`. Match the requested state to the live Editor, a background Blender job or an approved standalone module. Check the actual patch and relevant RNA in that process.
2. Inspect the affected file/scene/collection/object/data-block relationships and save state.
3. Identify context/mode/selection/active-object requirements before operators.
4. Identify shared data-blocks, linked libraries, topology-dependent data, parenting, constraints, modifiers, and animation dependencies before mutation.
5. Choose the narrowest Blender API boundary: operator, direct data API, BMesh, evaluated depsgraph, or specialized active overlay.
6. Make one bounded logical change.
7. Update and inspect the result in the correct space and frame. Validate exports separately from the scene. Report the build, target, observed outcome and any checks left unverified.
8. Preserve incidental user state and save only when the workflow requires it.

Read the relevant procedures before acting.

- [Python execution, RNA and background jobs](references/python-execution.md).
- `references/data-model-and-lifetime.md`.
- `references/context-modes-mesh-and-undo.md`.
- `references/files-transforms-and-evaluation.md`.
- `references/review-checklist.md`.
- [Measured geometry, camera transfer and session identity](references/mechanical-assets.md).
- `references/official-sources.md`.

## Baseline

- Object and Object Data are separate.
- Active Object and selection are separate.
- Context-sensitive operators require explicit context/mode reasoning.
- Edit Mode mesh work uses the Edit BMesh boundary.
- Evaluated data is different from source data.
- Shared data-block edits can affect multiple Objects.
- The Editor and CLI provide embedded `bpy`. An active `blender-mcp` can run that same API in the connected Editor. Direct CLI work needs no MCP.
- Keep Blender API calls on a safe Blender-owned lifetime/thread boundary.

## Guardrails

- No mechanical transform application or origin recentering.
- No blind deletion/purge of data-blocks.
- No assumption that an unsaved Blender file has a safe target path.
- No preference/factory reset as an authoring shortcut.
- No background Python thread that keeps calling Blender APIs after tool/script completion.
- No silent upgrade to APIs from another Blender major/minor line.

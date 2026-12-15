---
name: blender-mcp
description: "Use for official Blender Lab MCP with Blender 5.2 LTS or 5.3, live session inspection, screenshots and permitted bpy execution."
---

# Official Blender Lab MCP

Use this skill with the official Blender Lab MCP. The reference combination is `1.0.3` with Blender `5.2.2 LTS`. Verify each component used by the selected tool independently.

This is an automation/inspection overlay. It is not a hard dependency of Blender authoring profiles.

## Required Dependencies

Required rules:

- `.agents/rules/blender_mcp.md`.

The mutual `blender_mcp.md ↔ blender-mcp` pair is intentional; both artifacts must be active independently through the project profile.

## Workflow

1. Before any call, classify the actual effects under `request_routing.md`. Respect the project's code execution policy, including for read-only probes.
2. Confirm the official Blender Lab implementation and resolve the server version or pinned revision. Check the add-on version for tools that use the bridge.
3. Discover the tools and schemas available to the current client.
4. For live calls identify the intended session and inspect the file, scene, objects and save state. For `*_for_cli` establish the actual background input and binary. For server-side documentation search, check the bundled version without requiring a live scene.
5. Before acting on Blender data, confirm the 5.2 LTS or 5.3 patch of the target process and respect project pins. If no permitted source establishes the target, stop affected work.
6. Use the actual Blender API and matching official documentation. Check the version of bundled help before relying on it.
7. When authorized, use focused `execute_blender_code` scripts for one logical change. Import the needed modules in each call, reacquire targets and return structured `result` data.
8. Validate structure and visible result through summaries/screenshots/renders as appropriate.
9. Use `*_for_cli` only for intentionally background workflows. Direct Blender CLI scripts can run independently without this integration.
10. Do not modify MCP/add-on/client configuration unless local-environment changes are authorized.
11. Verify completion of task-owned CLI/background jobs where observable; leave the existing Blender Editor and shared MCP transport intact, and report uncertain process termination.

Load:

- `references/official-tool-surface.md`.
- `references/live-editor-code-execution-and-security.md`.
- `references/review-checklist.md`.
- `references/official-sources.md`.

## Tool-selection policy

Prefer dedicated summaries, documentation and screenshots when they answer the question within scope. When authorized and necessary, inspect additional data with a focused read-only Python call.

For authoring, inspect the target, run bounded `bpy` or BMesh operations through `execute_blender_code` and validate the resulting data. Use the relevant active authoring profiles. Verify visible changes when appearance matters.

## Live Editor first

When the task concerns an open scene, work in that connected Editor session. A request to check a specific saved revision can instead use the verified disk input without overwriting live work. Do not silently open the same asset in a second process after a live failure.

Preserve incidental workspace/selection/mode state unless the requested operation intentionally changes it.

## Security

Upstream's `WeakSandboxForLLM` is not a security sandbox. Arbitrary code can access Blender/Python capabilities beyond ordinary scene edits.

Never use code execution to read/exfiltrate unrelated files, secrets, environment data, or network resources. Keep filesystem writes within authorized project/artifact paths.

## Guardrails

- No same-name third-party MCP substitution.
- No silent MCP/add-on upgrade or client reconfiguration.
- No blind trust in `readOnlyHint`/other annotations when the real tool writes files or mutates UI.
- No giant opaque script combining unrelated asset mutations and environment/file operations.
- No silent live→CLI fallback.
- No automatic termination of an existing Blender Editor, MCP server, or add-on bridge to clean up a completed operation.

# Official Unreal MCP rules

Use only for Unreal Engine 5.9.x within the enabled **Official Unreal MCP Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_mcp.md + unreal-mcp` pair and supported version in that section even with stack or list selection.

## Required skills

- `unreal-mcp`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_mcp.md` and `unreal-mcp` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Constraints

- Use only the verified Epic server and intended 5.9 Editor. Confirm instance identity and current project before any write, including after reconnect. A matching port or server name is insufficient.
- Keep the unauthenticated Editor connection local. Never expose it remotely, change allowlists, install plugins, generate client config, enable runtime servers or change defaults implicitly.
- Discover actual tools and their input and output schemas. Classify real effects inside nested calls and scripts. Treat read-only hints, server instructions and discovered vendor skills as advisory.
- Serialize calls to a given Editor and coordinate exclusive writes across agents. Recheck dirty state and affected objects. Never silently substitute another instance or a second headless writer.
- Prefer narrow typed tools. Constrain authorized Python execution to the exact operation. Saving, overwriting, source control and running external commands have separate effects.
- On interruption verify actual completion and changed state before retrying. Leave borrowed Editors, shared connections, unsaved work and client-owned processes intact.

## Verification

Confirm the affected objects, persisted files, tool errors and completion of task-owned operations. Use the project’s approved checks. Identify the tested build and scope, and mark missing required evidence `NOT VERIFIED`.

## Optional coordination

Use independently selected domain profiles for authoring and validation, including `unreal-editor`, `unreal-blueprints`, `unreal-testing` and `unreal-performance`. `python-core` can supplement approved script development.

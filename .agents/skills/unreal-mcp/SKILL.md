---
name: unreal-mcp
description: "Use for Epic's experimental UE 5.9 Unreal MCP, Editor identity, tool discovery, scoped execution and verification."
---

# Official Unreal MCP

Use only for Unreal Engine 5.9.x within the enabled **Official Unreal MCP Profile** in `AGENT_PROJECT.md`. Require the exact `unreal_mcp.md + unreal-mcp` pair and supported version in that section even with stack or list selection.

## Required Dependencies

- `.agents/rules/unreal_mcp.md`
- `unreal-core`
- `.agents/rules/unreal_core.md`

The mutual dependency between `unreal_mcp.md` and `unreal-mcp` is intentional. Validate every required material independently through `.agents/rules/material_dependencies.md` before use. Report missing, inactive or conflicting entries without enabling them.

## Workflow

Follow `.agents/rules/request_routing.md` for the actual effects of each operation. Tool availability and profile selection grant no permission to change the project, a live session or local settings.

1. Distinguish Editor MCP, Unreal Assistant's agent connection and the separate Insights server. Resolve actual runtime, intended project, version, world and active operation.
2. Discover relevant tools and read current state. Confirm operation arguments, write boundaries, resources and expected postcondition.
3. Run only within the approved scope. Observe progress, resolve partial outcomes and re-read state before any further mutation.
4. Confirm the affected objects, persisted files, tool errors and completion of task-owned operations.

## References

Read the relevant procedure before acting. Check the installed version for API and tool details.

- [Identifying an Editor and discovering tools](references/discovery-and-routing.md)
- [Bounded calls and recovery](references/safe-execution.md)
- [Review checklist](references/review-checklist.md)
- [Official sources](references/official-sources.md)

## Optional coordination

Use independently selected domain profiles for authoring and validation, including `unreal-editor`, `unreal-blueprints`, `unreal-testing` and `unreal-performance`. `python-core` can supplement approved script development.

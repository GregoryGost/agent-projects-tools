# Legacy Obsidian task rule name

Do not activate this file in new or updated `AGENT_PROJECT.md` profiles.

The former combined Obsidian task rule has been split into:

- `.agents/rules/obsidian_taskbook.md` with the `obsidian-taskbook` profile and skill;
- `obsidian-mcp-core` for MCP-only vault access, safe edits, verification, fallback synchronization, and template/diagram preservation.

Taskbook writes remain subject to `.agents/rules/request_routing.md` and its side-effect gate.

This compatibility stub must not activate task planning, task creation, status changes, checks, overview maintenance, fallback writes, synchronization, or archive behavior by itself.

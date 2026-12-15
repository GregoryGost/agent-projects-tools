# Official Sources — Blender Lab MCP

- Blender Lab MCP page: https://www.blender.org/lab/mcp-server/
- Official source repository: https://projects.blender.org/lab/blender_mcp
- Official releases: https://projects.blender.org/lab/blender_mcp/releases
- Official setup wiki: https://projects.blender.org/lab/blender_mcp/wiki/Setup
- Blender 5.2 LTS [API](https://docs.blender.org/api/5.2/) and [manual](https://docs.blender.org/manual/en/5.2/)
- Blender 5.3 [API](https://docs.blender.org/api/5.3/) and [manual](https://docs.blender.org/manual/en/5.3/)

## Priority baseline

- Official MCP/add-on: `1.0.3`.
- The reference Editor is `5.2.2 LTS`. For 5.3, verify the live connection, current tool schemas and the behavior needed for the task independently. A minimum add-on version check cannot establish compatibility.

## Source precedence

For MCP tools, use the live catalog and pinned implementation, then the official release and source. For Blender semantics, use the actual Editor RNA and matching official Python API and manual first. The server ships its own documentation. Use it for version-sensitive decisions only after matching the documentation version to the Editor. Treat curated notes as supplementary.

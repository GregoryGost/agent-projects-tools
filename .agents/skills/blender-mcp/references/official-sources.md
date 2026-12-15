# Official Sources — Blender Lab MCP

- Blender Lab MCP page: https://www.blender.org/lab/mcp-server/
- Official source repository: https://projects.blender.org/lab/blender_mcp
- Official releases: https://projects.blender.org/lab/blender_mcp/releases
- Official setup wiki: https://projects.blender.org/lab/blender_mcp/wiki/Setup
- [Tool catalog](https://projects.blender.org/lab/blender_mcp/src/branch/main/readme_tools.rst) and [implementation history for background input handling](https://projects.blender.org/lab/blender_mcp/commits/branch/main/mcp). Select the configured revision before relying on implementation details.
- Blender 5.2 LTS [API](https://docs.blender.org/api/5.2/) and [manual](https://docs.blender.org/manual/en/5.2/)
- Blender 5.3 [API](https://docs.blender.org/api/5.3/) and [manual](https://docs.blender.org/manual/en/5.3/)

## Priority baseline

- Official MCP/add-on: `1.0.3`.
- The reference Editor is `5.2.2 LTS`. For 5.3, verify the current tool schemas and required behavior independently. Check the bridge for live operations and the background process for CLI jobs. A minimum add-on version check cannot establish compatibility.

## Source precedence

For MCP tools, use the live catalog and pinned implementation, then the official release and source. For Blender semantics, use the actual Editor RNA and matching official Python API and manual first. The server ships its own documentation. Use it for version-sensitive decisions only after matching the documentation version to the Editor. Treat curated notes as supplementary.

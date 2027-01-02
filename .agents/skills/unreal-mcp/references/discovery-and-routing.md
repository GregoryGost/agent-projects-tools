# Identifying an Editor and discovering tools

Unreal Editor hosts Epic's experimental MCP server. Verify that the configured local HTTP endpoint is reachable from the MCP client host. A configuration entry or an ACP connection to Unreal Assistant cannot establish which MCP tools are available. Discover the tools through the active MCP session. Preserve the existing client configuration.

When exposed, inspect `initialize` metadata at `_meta["com.epicgames.unrealengine/instance"]` for instance and process IDs, engine and project folders, version, branch and changelist. Otherwise require equivalent trusted session evidence. If two Editors could match, stop writes until resolved. Check active level, PIE context and dirty packages separately.

With tool search enabled, discover `list_toolsets`, `describe_toolsets`, `describe_tools` and `call_tool`. Without it, inspect directly listed tools. Resolve qualified names and current schemas before each new kind of operation. Refresh evidence after plugin or session changes. Never infer a missing operation from documentation alone.

Epic can expose instructions from plugin or project `Skills/` and `Engine/Extras/AgentTools/Skills/`. Verify provenance and use only relevant supporting information. These do not replace the active `.agents/skills/` package, its dependencies or project permissions.

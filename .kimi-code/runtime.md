# Kimi Code runtime adapter

Support targets the new Node.js-based Kimi Code runtime, not the older Python kimi-cli. This file is project instruction material, not native configuration. Apply .agents/rules/request_routing.md first; read AGENT_PROJECT.md and all applicable common materials. Verify actual CLI/runtime version, interface and exposed tool schema in the executing environment (including VS Code remote/WSL workspaces), not merely the extension version or directory presence. If the necessary capability is missing or unverified, report the affected blocker without a client/role/model substitution.

## Native discovery and tool boundaries

- Kimi discovers project .agents/skills/ and .kimi-code/agents/ at the Git root. AGENTS.md provides shared instructions; .agents/rules/ and AGENT_PROJECT.md are explicitly read by bootstrap, not natively activated by their presence. Skill discovery or invocation cannot grant project activation.
- Select only the stable IDs in AGENT_PROJECT.md and the corresponding native kebab-case definitions from .kimi-code/agents/ (e.g. database_architect -> database-architect). Verify effective role discovery, source/version, precedence and no higher-priority same-name override. A plugin/managed/user/project collision or missing definition blocks that assignment. Do not use built-in coder/explore/plan as substitutes.
- Definitions wrap the effective default prompt with ${base_prompt}, then apply the delegated specialist contract. No main-agent override is installed. Nested dispatch/resumption is disabled in the generated custom roles (subagents: [], disallowedTools Agent and AgentSwarm); all assignments are primary-owned. These definitions deliberately do not hard-disable every write tool in read-only specialists: the common policy permits their own assigned report in authorized local-ephemeral mode. Their read-only code/external-system restrictions and narrow report exception remain mandatory, not a new technical path sandbox. Do not broaden tool or client permissions to overcome a report blocker; use the common in-session fallback and report the reason.

## Models and thinking

- Model and effort are not supported as per-role frontmatter bindings. Use the actual [secondary_model] user config and the model aliases announced by the runtime. With a configured pool, select the explicit verified role alias via Agent.model (or the explicitly selected verified pool default); alias must be in the actual pool. Without a configured pool omit model; the child inherits the caller's model/thinking. The project must explicitly select that inheritance, not infer it from missing config.
- Verify effective thinking for each required role. Pool default_effort takes precedence when configured; otherwise consult the actual thinking/model configuration and supported efforts. Agent does not expose a documented per-dispatch effort override. If required model/effort cannot be verified or represented, block the affected assignment. No inferred cross-vendor equivalence or silent fallback. The project profile does not modify user settings.

## Fresh dispatch and lifecycle

Dispatch is allowed only if this client is explicitly in the project's Delegated clients. Never waive a mandatory gate or substitute a role because this client is not delegated or its capabilities are unavailable.

Apply .agents/rules/subagent_coordination.md and the common Architecture Gate, DBA and Validation Gate without weakening them.
- Use only a fresh Agent call with explicit subagent_type (the verified kebab-case role), description and complete bounded prompt. Omit resume entirely; never resume a previous instance. Use the explicit verified model binding according to the policy above. Set run_in_background: false (or omit it when documented foreground is the default); foreground is this adapter's initial supported workflow. Several independent foreground calls may be used only when the actual runtime supports them and ownership is disjoint. Do not use AgentSwarm, Tower or other orchestration modes in this adapter.
- A fresh Agent context lacks parent conversation history; provide the current original request, restrictions, authorized scope, baseline, gates and assigned verified predecessor evidence in its prompt. Verify the correlation of each new invocation and complete result against its role, scope, assignment ID, baseline and decision version. Do not fabricate a thread ID if the client returns only the correlated result.
- Foreground waits for the subagent result; an interrupted, failed, timed-out or incomplete result is never acceptance. If a gate reopens mid-assignment, use the actual supported cancellation mechanism, wait for terminal outcome and verify quiescence/partial writes before affected work resumes. If this cannot be confirmed, keep affected work blocked. No assumed Codex wait/close/send_message APIs. Do not assume that completed Agent means all external resources were released. Recover explicit gate evidence after compaction and verify resource ownership/cleanup as in the common rules.

## User configuration and optional hook

The examples are inert. Kimi user config is $KIMI_CODE_HOME/config.toml (default ~/.kimi-code/config.toml). Merge only approved settings into the existing configuration; do not replace it or set permissive defaults. Hooks live in user config or trusted local plugins, not an automatically loaded project hook file. .kimi-code/config.example.toml demonstrates an optional PreToolUse hook for Agent and AgentSwarm; copy the script to a reviewed trusted absolute LOCAL path outside untrusted repositories, and configure that path using the host's available Python 3 executable. The matcher applies globally to that user's sessions: it blocks AgentSwarm and any Agent resume even outside this project. Install only if this scope is wanted; otherwise leave the example inert. The script runs on the client host even for a remote session. Kimi exits 2 to block, but script failure/timeout is fail-open; the rule and actual tool authorization remain mandatory. Test with the installed client/schema, not just unit tests.

## MCP and resource ownership

Kimi reads user mcp.json and project-root .kimi-code/mcp.json; project entries can override user entries. .kimi-code/mcp.example.json is an inert example. Configure only approved servers and operation scopes, merge rather than overwrite existing config, keep credentials in a verified environment/approved store (never in committed config). HTTP/SSE bearerTokenEnvVar is the environment variable name, not the token. Use actual exposed MCP tools (including deferred discovery) and verify connection, version and operation identity; do not treat a configured entry as available. Client-managed/shared MCP connections and stdio child processes are not owned by an individual task. A browser close or agent completion does not terminate a client-managed MCP server; only clean up verified task-owned resources and report unresolved cleanup. Do not install/configure integrations as an incidental step.

Official references:
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/agents.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/skills.html
- https://moonshotai.github.io/kimi-code/en/reference/tools.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/configuration/config-files.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/hooks.html
- https://www.kimi.com/code/docs/en/kimi-code-cli/customization/mcp.html

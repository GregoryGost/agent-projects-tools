# Codex runtime adapter

This is project instruction material, not native Codex configuration and not an independent authorization source. Apply the mandatory request-routing gate first; read AGENT_PROJECT.md and the active common materials. Use this adapter only for a verified Codex session supported by the project. Verify the actual runtime/version, tool schema, workspace and effective role/model/effort. A file's presence is not evidence that the client loaded it.

## Discovery and model bindings

- Root AGENTS.md and .agents/skills/ are shared; .agents/rules/ and AGENT_PROJECT.md are explicitly loaded by the bootstrap, not Codex execution rules. Native custom definitions are .codex/agents/<stable_role_id>.toml. Only the roles selected in AGENT_PROJECT.md may be used. Confirm the effective loaded definition and model/effort; do not use a shadowing same-name definition or substitute a built-in role.
- TOML definitions carry name, description, model, model_reasoning_effort and developer_instructions; the project profile does not select the current primary model. Configure the primary in the actual client or its authorized .codex/config.toml. Preserve inherited sandbox/permission constraints; disabled permission-request features in role definitions do not create an independent filesystem sandbox.
- Verify the actual project root and effective skill source, especially with multi-root workspaces, nested repositories or same-named user/project packages. Apply only the selected project's exact entrypoint and transitive dependencies; native discovery or invocation is not activation. Use an IDE/client interface only if automatic saves or other side effects remain within the current authorized scope.
- Preserve the exact common role IDs and bindings. The generated definitions are self-contained; .agents/roles/ is the source repository's maintenance material and need not be copied to target projects. Use the actual skill/MCP tool interface; discovery never overrides project activation.

## Fresh dispatch and lifecycle

Dispatch is allowed only if this client is explicitly in the project's Delegated clients. Never waive a mandatory gate or substitute a role because this client is not delegated or its capabilities are unavailable.

Apply .agents/rules/subagent_coordination.md and all common architecture/DBA/validation gates. With verified MultiAgentV2 use spawn_agent with the explicit selected role and fork_turns: "none". Omitting the field or using "all"/numeric forks does not create a fresh no-history context. On an older verified schema use fork_context: false only when that schema documents it; never mix the two parameters. If neither mechanism is verified, block affected delegation.
- Never call followup_task or reuse/resume a previous assignment. send_message, if exposed, may only clarify, steer or stop an active assignment within its existing scope. New assignments always start fresh.
- For blind asset assignments, blind reviews by `gameplay_reviewer` or `simulation_reviewer` and isolated control builds the common packet uses the neutral excerpt under `request_routing.md` and `subagent_coordination.md`. Keep all operative requirements, restrictions and binding decisions. Exclude prior conclusions, answer-bearing descriptions and predecessor reports from all invocation fields. Block the blind check if this cannot be done without changing the request.
- Pass the full common bounded assignment packet to each fresh thread, including task/assignment/stage/logical report identity, verified client/role/model binding and effective persistence mode/authorization. Confirm new invocation identity and the complete correlated report against the common contract before dependent dispatch. An in-session report does not require a disk path; local publication requires the verified full assigned file, not just a receipt. Respect thread capacity; wait/close finished threads using the actual available tools. Closing a thread is not evidence its commands or owned resources stopped. Nested dispatch is permitted only where the actual selected policy and runtime allow it; the same gates apply.
- Before a gate reopens or work resumes after interruption/compaction, verify current authorization, applicable decision and report evidence, and actual quiescence. Shared workspace ownership and .agent-handoffs/ remain governed by the common rule.

## Optional guard and integrations

The example .codex/hooks.example.json is inert. On separately authorized trusted setup, configure .codex/hooks.json with absolute local paths and the actual supported hook schema; run .codex/hooks/tests. The hook is a supplementary check, not a permission boundary or guarantee of runtime compatibility. Do not copy or execute untrusted repository hooks automatically.

Configure MCP only through verified Codex configuration (for example mcp_servers in the appropriate config.toml). Use the project-declared server identity, credentials source, approved operations and actual exposed tool names. Do not copy Kimi JSON as Codex config or silently install/connect tools. MCP/browser processes managed by the client may be shared; apply the common ownership and cleanup rule.

Sources: https://learn.chatgpt.com/docs/agent-configuration/subagents ; https://learn.chatgpt.com/docs/hooks ; https://learn.chatgpt.com/docs/config-file/config-reference ; https://github.com/openai/codex/blob/main/codex-rs/core/src/tools/handlers/multi_agents_v2/spawn.rs

# Agent Bootstrap

Determine the repository mode and intended project root from verified workspace evidence before doing work. Resolve the mandatory routing rule and subsequent profile/material paths against that root, not an arbitrary nested working directory or a same-named file in another workspace.

## Mandatory Request Routing

`.agents/rules/request_routing.md` is mandatory in both target projects and the `agent-projects-tools` template repository.

Before any task-specific tool call, file edit, MCP operation, external-system call, or final answer:

1. Read and apply `.agents/rules/request_routing.md`.
2. Classify the current user message independently from previous turns.
3. Resolve the allowed and forbidden surfaces and side effects.
4. Continue only within the selected mode and surface gate.

The initial non-mutating read of `.agents/rules/request_routing.md` is the only bootstrap file operation allowed before its gate is resolved. If the client cannot identify the intended root or safely read without automatic saves or other unauthorized side effects, report the blocker; do not start affected work or change client settings as a workaround. This rule does not depend on `AGENT_PROJECT.md` activation and must not be omitted, set to `none`, disabled, or replaced by another routing rule.

## Target Project Mode

Use this mode in a project that consumes rules, skills, and the project profile from this repository.

1. Apply the mandatory request-routing gate above.
2. Check for legacy `CODEX_PROJECT.md` by file presence before using a project profile. If present (alone or alongside the new profile), report an incomplete major-version migration and stop affected project work; do not merge or fall back to legacy policy. Only an explicitly authorized migration may inspect/convert the legacy profile within its bounded scope. Otherwise read `AGENT_PROJECT.md` when it exists; this is the sole source of truth for project-specific stack choices, paths, natural-language/style profile, dependency policy, migration policy, validation commands, and enabled external systems.
3. If `AGENT_PROJECT.md` is missing or incomplete, inspect repository evidence first: manifests, package manager files, lockfiles, framework configs, source tree, test configs, build configs, and documentation.
4. If the project type and active profiles can be determined with confidence, create or update `AGENT_PROJECT.md` (only when the current request permits profile setup/change) from `.agents/project.template.md`. If material choices remain ambiguous, ask the user before creating or changing the profile.
5. Resolve activation for additional rules and skills from exact entries in `Active Rules`, exact entries in `Active Skills`, active stack profiles, and enabled specialized profile sections.
6. Before applying an active rule or skill, read its entrypoint.
7. When the entrypoint declares hard dependencies, require `.agents/rules/material_dependencies.md` to exist and apply it as a conditional bootstrap support rule, even when it is not listed in `Active Rules`.
8. If the validator file is missing or a required dependency is invalid, report the profile error and do not apply the dependent artifact.
9. Apply only materials that match the task, are active through an allowed signal, and have valid required dependencies.
10. Report conflicting activation signals instead of guessing. Optional activation entries cannot disable `request_routing.md`.

## Client Runtime Resolution

- The target profile declares supported clients and their adapter paths. Before any client-specific action or delegation, identify the actual executing client, version, workspace and exposed tool schema from trusted session/runtime evidence, not from directories, selected models or file names. A multi-client repository uses exactly one actual runtime per session. A missing or ambiguous supported-client declaration, or a client not selected by the profile, blocks affected client-specific work.
- Read the applicable adapter (`.codex/runtime.md`, `.kimi-code/runtime.md` or `.kilo/runtime.md`) before using its capabilities; verify selected role definitions and model/effort policy against the actual session. Missing adapter, incompatible tools, unverified model/effort, shadowed roles or ambiguous runtime block affected client-specific work; report the gap. Do not silently substitute another client, model, role or built-in agent. General read-only work may continue within the request gate; required delegation/validation gates remain controlling.
- Runtime adapters are not authorization sources, active subject-matter rules or automatic configuration. Never load a client's configuration example as active settings, install a hook, or modify user settings without separate authorization. Discovery of a skill or role by any client does not activate it in this project's policy.

## Active Material Execution Invariants

- Resolve applicable rules and skills only from activation signals allowed by this bootstrap and `AGENT_PROJECT.md`.
- Read every applicable rule or skill entrypoint from the verified project root before relying on it. If a client resolves a same-named skill from another scope, use the exact active project entrypoint instead; do not substitute another package or infer activation from the client catalog. A remembered workflow, previous tool result, prior conversation, or generic capability is not a substitute for the current active entrypoint.
- Validate declared hard dependencies before applying the dependent artifact.
- An active rule or skill may narrow the selected request mode, allowed surfaces, side effects, or output format, but cannot broaden authorization from the current user message.
- Before a mutation, the candidate action must satisfy both request routing and every applicable active material. A prohibition from either boundary wins.
- When an agent starts an operation that may leave a task-scoped process, browser, test server, container, watcher, debugger, or other runtime resource behind, identify whether it is exclusively controlled, borrowed/shared, client-managed, or intentionally persistent; recheck ownership before shutdown. Use the active tool-specific shutdown path for exclusively owned temporary resources on success, failure, timeout, or interruption, then verify completion when observable. Do not stop unrelated or client-managed processes by name/port alone; report unresolved resources through the existing result/handoff. This does not require tracking every short-lived command, installing monitors, or altering tool configuration.

## Delegated Work

- The profile's project-wide `Subagents enabled` and `Delegated clients` selections control dispatch. A client outside that explicit delegated subset must not spawn agents or be used to waive required architecture/DBA/independent-validation gates: if a required assignment cannot run, block its affected scope. Independently permitted work may continue only when all applicable gates permit it.
- When a target project enables delegation, `.agents/rules/subagent_coordination.md` becomes mandatory bootstrap support before the primary dispatches or a specialist acts. It does not require an optional Active Rules entry; missing it blocks delegation but never authorizes unrelated writes.
- When explicitly asked to enable `local-ephemeral` in a target project, complete and verify its configuration, synchronized selected role/rule contracts, Git exclusion and safe root initialization under `subagent_coordination.md`; do not report activation from configuration alone. For each authorized delegated task, resolve the effective persistence mode. Before every fresh dispatch, assign and pass the logical task/assignment/stage/report identity, effective persistence mode and verified client/role/model binding. Only for authorized local publication assign unique report paths and verify the actual publications and task index before dependent dispatch and final acceptance; for in-session-only validate the complete correlated response without any disk path or filesystem setup. Each subagent publishes its own report, including creating missing authorized directories; the primary owns validation, the index and canonical decisions. Report any fallback explicitly.
- Default to authorized executable application/test-code implementation only (`software`). Explicit `Delegation domains` in the target profile can select a subset of `software`, `3d-assets`, `mechanical-cad`, `engineering-drawings` and `game-content`. Only selected asset domains permit scoped asset implementation and standalone read-only asset review under `subagent_coordination.md`. Ordinary documentation, comments, docstrings, instructions and general analysis remain non-delegable. The primary chooses relevant roles rather than launching all agents; preserve active rule/skill activation and request_routing.md in every handoff. Delegation never expands user authorization, sandbox permissions or allowed side effects.
- Apply the selected review depth to each specified scope. Independent assignments may repeat a role with fresh contexts and distinct reports, subject to runtime capacity. Keep code, source assets and engine content under their own permissions. A controlled rebuild from issued drawings needs verified input isolation and authorized model output.
- For a model, assembly, drawing or game asset, identify the checked revision and dependencies. Keep independent review blind to prior verdicts and author explanations. Require a new history-free assignment for each review and correction. Apply software gates separately to generator or runtime code.
- Before dependent work, the primary explicitly selects a scope-specific Architecture Gate state: NOT_REQUIRED when architects are not appointed, or PENDING immediately when both architects are appointed (even mid-task). PENDING, REOPENED and architecture BLOCKED bar affected downstream design, test scenario authoring, code/test edits, testing and acceptance by the PRIMARY and all subagents. Bounded authorized read-only research, architecture proposals/critique and factual diagnosis remain permitted.
- When a target selects `database_architect`, the primary must screen data-impacting code/test work: material data design, migration, transactional integrity, privacy/tenant isolation, resilience or substantial performance risk requires a scoped database assessment. Keep `db_assessment_status` separate from Architecture Gate; a required PENDING, CHANGES_REQUIRED, BLOCKED or STALE assessment blocks affected DOWNSTREAM implementation planning, code/test edits, test execution and acceptance, including with Architecture Gate NOT_REQUIRED. Bounded read-only architecture proposals, specialist review and factual investigation remain permitted while existing Architecture Gate rules allow them. Before APPROVED require DBA CLEAR for the exact canonical candidate when mandatory. DBA is NOT a third general-architect endorsement; do not waive a required specialist solely because both architects agree.
- BOTH architects must endorse the identical canonical final design revision; only then may the primary issue an approved, scoped Architecture Handoff with an explicit decision_version. Pass its current scope/version/contracts to downstream agents. If approvals, scope or source of truth cannot be verified, stop dependent work; never silently deselect architects to bypass the gate.
- When architecture is appointed mid-task or reopened, the primary requests interruption of affected agents, waits for acknowledgment/completion when supported, verifies any in-flight commands and partial writes, and confirms the shared workspace is quiescent before proceeding. A stop message alone is not a verified pause. Keep affected writes blocked when the pause cannot be confirmed.
- Classify implementation violation of a correct architectural contract as an IMPLEMENTATION defect and return it to the implementer; reopen architecture only when evidence shows the approved DESIGN itself is invalid. For ambiguous causes, suspend affected writes for bounded read-only investigation. Architecture Gate is independent of testing_status: a test-environment BLOCKED verdict is not an architecture BLOCKED state.
- Apart from their own authorized local handoff publication under `subagent_coordination.md`, the test_engineer edits only assigned test paths; software implementers edit only assigned code/test paths. Each asset author edits only assigned outputs in its own domain. Acceptance applies to an identified stable snapshot of code, tests, fixtures and relevant config, including uncommitted inputs; rerun affected checks after material changes. Independent code review is required when assigned or mandated. The primary owns final integration and acceptance.
- Manage thread capacity by waiting for results or closing finished threads. Every new assignment must use the active runtime adapter's verified fresh no-history dispatch; never resume or reuse a previous assignment. Transfer only bounded, verified predecessor reports through the primary under `subagent_coordination.md`. For overlapping agent sessions, confirm exclusive writing ownership or isolation before mutations. After context compression/resumption, recover the explicit NOT_REQUIRED decision or, for APPROVED scopes, the authoritative handoff, together with current authorization; fail closed when required evidence is missing. Do not automatically create task notes, Obsidian contexts, Git worktrees or CI tests.

## Template Repository Mode

Use this mode when working in the `agent-projects-tools` source repository itself.

1. Apply the mandatory request-routing gate above.
2. Do not create `AGENT_PROJECT.md` or legacy `CODEX_PROJECT.md`; their absence is intentional in this template repository.
3. Read `README.md`, `.agents/project.template.md`, and the rules, skills, metadata, and references directly relevant to the requested repository change.
4. Apply `.agents/rules/material_dependencies.md` when adding, changing, or reviewing dependency declarations.
5. Treat `.agents/project.template.md`, `.agents/rules/`, `.agents/roles/`, `.codex/agents/`, `.kimi-code/agents/`, `.kilo/agents/`, the runtime adapters, and `.agents/skills/` as source artifacts being maintained, not as an active application stack.
6. Check affected cross-references, profile identifiers, rule names, skill names, hard dependencies, metadata, and README coverage before completing a change.

Keep `AGENTS.md` small. Detailed workflows belong in `.agents/rules/`, `.agents/skills/`, or skill `references/`.

## Hard Constraints

- `.agents/rules/request_routing.md` must exist and be applied for every new user message in both repository modes.
- Never omit, disable, replace, or set the mandatory request-routing rule to `none` in a target project's `AGENT_PROJECT.md`.
- `.agents/rules/subagent_coordination.md` is conditionally mandatory when a target project enables delegation; this rule cannot expand the current request's permissions.
- `.agents/rules/material_dependencies.md` is conditionally mandatory whenever an active artifact declares hard dependencies; it does not require a separate `Active Rules` entry.
- Do not apply a dependent artifact when the validator file or any required rule or skill is missing, inactive, disabled, ambiguous, or set to `none`.
- Do not silently activate missing dependencies or unrelated overlays.
- `.agents/project.template.md` is a template, not an active rule. Do not load it as a rule after a target project's `AGENT_PROJECT.md` is complete.
- Never create `AGENT_PROJECT.md` or legacy `CODEX_PROJECT.md` inside the `agent-projects-tools` template repository.
- In a target project, use repository metadata for profile discovery, but do not invent project-specific stack choices when material evidence is missing or ambiguous.
- Do not add new dependencies unless the user explicitly approves it or the target project's `AGENT_PROJECT.md` explicitly allows it.
- Do not silently resolve contradictory activation entries.
- In the template repository, activation restrictions do not prevent reviewing or editing an artifact directly in the requested maintenance scope.
- If Obsidian is enabled in a target project's `AGENT_PROJECT.md`, use only the configured Obsidian MCP server for vault content.
- If Obsidian MCP is unavailable, use only the fallback outbox paths declared in the target project's `AGENT_PROJECT.md`, then synchronize through MCP after successful verification.
- You need to remember what rules and what skills are available and use them when necessary.
- It is impossible to draw any conclusions based only on superficial data; it is necessary to conduct an analysis as deeply and in detail as possible.

## Review Expectations

- Review code and tests together when the task touches implementation.
- In target projects, apply relevant rules and specialist skills only after activation and required-dependency validation.
- In the template repository, review the requested artifacts together with directly dependent rules, skills, references, metadata, and README entries.
- Run or report the relevant validation commands declared by the target project's `AGENT_PROJECT.md` when possible.

# Agent Project Profile Template

This file is a detailed template. Copy it to the repository root as `AGENT_PROJECT.md` and replace placeholders.

This template is not a rule. Keep it outside `.agents/rules/`.

## Activation Semantics

The template may list many possible profiles, rules, skills, commands, and policy blocks.

`.agents/rules/request_routing.md` is a mandatory bootstrap rule. It is always active, does not depend on any stack profile, and must be applied before task-specific tool calls, edits, MCP operations, external-system calls, or final answers.

`.agents/rules/material_dependencies.md` is a conditional bootstrap support rule. It must be present whenever any active rule or skill declares hard dependencies. `AGENTS.md` applies it directly; it does not require an `Active Rules` entry and must not be set to `none` when dependency validation is required.

The final `AGENT_PROJECT.md` must contain:

- the required routing rule `.agents/rules/request_routing.md`;
- Agent Runtime Profiles with explicit supported clients and adapter declarations;
- active stack profiles;
- active additional rule files;
- active skills;
- active commands;
- active integrations;
- project-specific policies.

Omitted entries and entries set to `none` are inactive only for optional profiles, rules, skills, commands, integrations, and policy blocks. Remove unused optional sections from the final `AGENT_PROJECT.md`.

The required routing rule must not be removed, omitted, disabled, replaced, or set to `none`. Conflicting optional activation entries cannot deactivate it.

When selected materials declare hard dependencies, copy `.agents/rules/material_dependencies.md` together with them. Missing dependency-validation support makes the selected dependent material invalid even though the validator itself is not listed in `Active Rules`.

Version-specific profiles are valid only when their specialized section declares a supported version and the exact active rule/skill pair. A task mention does not bypass profile activation or version boundaries.

## Execution Contract

Request authorization is controlled by `.agents/rules/request_routing.md`.
`AGENT_PROJECT.md` declares project capabilities, active materials, and
project-specific policy; it does not itself authorize side effects.

Active rules and skills may further narrow request modes, surfaces, mutations,
or output contracts. They cannot broaden the scope authorized by the current
user request.

Applicable active materials must be resolved through the activation model, their
entrypoints read, and their hard dependencies validated before they are applied.

## Project Discovery Rule

When `AGENT_PROJECT.md` is missing, infer the project profile from repository files first: manifests, package manager files, lockfiles, framework configs, source tree, test configs, build configs, and documentation.

If the project type, stack, or intended active profiles cannot be determined with confidence from repository files, ask the user before creating `AGENT_PROJECT.md`.

## Project Identity

- Project key: `<PROJECT_KEY>`
- Workspace: `<WORKSPACE_NAME>`
- Project type: `<backend / frontend / fullstack / game / library / cli / embedded / firmware / infrastructure / documentation / mixed / other>`
- Primary programming languages: `<Python / TypeScript / JavaScript / C# / C / C++ / Go / Rust / Java / none / other>`
- Secondary programming languages: `<list or none>`

## Natural Language Profile

- User-facing answers language: `<language>`
- Git commit text language: `<language>`
- Documentation language policy: `<language rule>`
- Test/comment natural language policy: `<language rule>`
- Keep identifiers, library names, protocol names, command names, paths, package names, and other proper names in English or original language: `<yes/no>`

## Agent Runtime Profiles

- Supported clients: <explicit nonempty subset of codex, kimi-code, kilo>. The legacy value `both` still means only `codex` and `kimi-code`. Select `kilo` explicitly.
- Codex (if supported): `.codex/runtime.md`; verified version/interface and execution workspace: <value / unverified>; configured primary model/effort: <value / unverified>.
- Kimi Code (if supported): `.kimi-code/runtime.md`; verified new Kimi Code runtime version/interface, client host and execution workspace: <value / unverified>; environment mode: <direct/local-to-workspace / Kimi remote binding with verified environment ID>; configured primary model/thinking: <value / unverified>; effective instruction/role/skill discovery and safe editor read/save behavior: <verified details / unverified>. Kimi remote bindings do not discover role files on the remote target; require verified matching client-side definitions before delegation. No implicit installation or setting changes.
- Kilo Code (if supported) uses `.kilo/runtime.md`. Record <verified version, CLI or VS Code, extension host, workspace root, primary provider/model and variant, effective instruction and skill sources, tool schema, permissions and save behavior / unverified>.
- Select the actual executing runtime from trusted current session/tool evidence. These entries are project policy, not client configuration. Directory presence, a model name or an IDE extension alone does not establish the active client. Missing or unknown runtime capabilities block affected client-specific operations; report gaps without substituting clients or weakening gates.
- For migration, see README: never combine this profile with `CODEX_PROJECT.md`; legacy-only or dual profiles require an explicit migration before normal affected work.

## Agent Roles And Model Selection (Optional)

Keep only when the target project enables delegation for one or more authorized domains. Copy the native definitions for every selected role and every supported delegated client, together with the corresponding runtime adapter and `.agents/rules/subagent_coordination.md`. This policy does not itself configure a running client, grant permission or activate a material. Generated definitions are self-contained; the canonical role sources and generator are maintained in the template repository, not required in target projects.

- Subagents enabled: <yes / no> (project-wide policy).
- Delegated clients: <explicit nonempty subset of Supported clients when enabled / none when disabled>. A supported client without delegation may perform only otherwise permitted work; it cannot waive required architecture/DBA/test/review gates. If a required assignment cannot run in the actual client, block the affected scope. Do not silently disable selected roles or the project-wide policy.
- Delegation domains: <explicit subset of software / 3d-assets / mechanical-cad / engineering-drawings / game-content, or none>. Omission preserves software alone. A list replaces that default. Keep software for executable application/test-code implementation. Only selected asset domains permit scoped asset implementation and standalone read-only asset review. Ordinary documentation, comments and instructions remain excluded.
- Independent asset checks when applicable: <scope, required specialists, evidence, candidate identity and acceptance criteria>. Follow the blind first-pass protocol in `subagent_coordination.md`. Every recheck uses a new no-history assignment. Standalone review always uses `in-session-only` with no writes.
- For fidelity review when applicable: <source snapshot, critical regions, independent evidence and required outcomes>. Withhold proposed answers and other inventories during blind review. The primary reconciles omissions and additions after independent reports, including the effects of corrections.
- Selected roles: <explicit stable role identifiers from the table / none>. A role is selected once, with a binding for each explicitly delegated client. Do not infer selection from installed files; no built-in substitute.
- Model availability: confirm the selected client, actual role identity, model and effort/thinking contract against the executing runtime/account. Do not claim equivalent cross-vendor reasoning levels or silently substitute.
- Kimi Code model policy (when delegated): <explicit pool aliases per role or explicit configured pool default / inherit-caller without a pool>; record actual verified thinking configuration. With a multi-entry pool use verified role aliases, or an explicitly selected verified default; with a single-entry pool omit model and verify its pinned default; without a pool omit model and verify the explicitly accepted inherited model/thinking. Recheck effective model and effort at each dispatch, including runtime configuration changes. See the runtime adapter for effort precedence and blocking conditions. There is no per-dispatch effort override in the documented Agent tool. Unresolved mandatory role bindings block affected work.
- Kilo Code model policy (when delegated) records <approved provider/model and variant for each stable ID or explicitly verified inheritance, including verified absence of a variant>. Record local-only or other routing constraints and evidence for the effective child binding. Check overrides before dispatch and on return. The generated definitions do not select a provider or copy another client's reasoning effort. Use `task` with the exact selected ID as `subagent_type` and omit `task_id`.
- Kilo Swarm isolation (when delegated): <board disabled / both `board_read` and `board_post` denied for the child / unverified>. Record the source of evidence for the selected roles and host. Recheck effective access before independent dispatch and on return under `.kilo/runtime.md`. Unverified isolation blocks the affected independent check.
- Fresh thread policy: EVERY delegated assignment uses a new no-history context through the verified runtime adapter; no resume, follow-up assignment or reuse.
- Subagent handoff persistence: <in-session-only / local-ephemeral> (default `in-session-only`; explicitly selected `local-ephemeral` requires publication by each assigned subagent within the narrow authorized implementation workflow in `request_routing.md`).
- Handoff root when authorized: `.agent-handoffs/` (safe initialized target-project directory, excluded in its `.gitignore`, no tracked reports or automatic commits; setup verified when explicitly enabled).

| Stable role ID | Codex definition | Codex model / effort | Kimi Code definition | Kimi Code model binding / thinking | Kilo Code definition | Kilo Code model binding / variant |
| --- | --- | --- | --- | --- | --- | --- |
| architect_stability | .codex/agents/architect_stability.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/architect-stability.md | <verified binding / effort> | .kilo/agents/architect_stability.md | <verified binding / variant> |
| architect_evolution | .codex/agents/architect_evolution.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/architect-evolution.md | <verified binding / effort> | .kilo/agents/architect_evolution.md | <verified binding / variant> |
| database_architect | .codex/agents/database_architect.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/database-architect.md | <verified binding / effort> | .kilo/agents/database_architect.md | <verified binding / variant> |
| code_explorer | .codex/agents/code_explorer.toml | gpt-6-luna / high | .kimi-code/agents/code-explorer.md | <verified binding / effort> | .kilo/agents/code_explorer.md | <verified binding / variant> |
| docs_researcher | .codex/agents/docs_researcher.toml | gpt-6-luna / high | .kimi-code/agents/docs-researcher.md | <verified binding / effort> | .kilo/agents/docs_researcher.md | <verified binding / variant> |
| complex_implementer | .codex/agents/complex_implementer.toml | gpt-6.2-sol / high | .kimi-code/agents/complex-implementer.md | <verified binding / effort> | .kilo/agents/complex_implementer.md | <verified binding / variant> |
| simple_implementer | .codex/agents/simple_implementer.toml | gpt-6-luna / high | .kimi-code/agents/simple-implementer.md | <verified binding / effort> | .kilo/agents/simple_implementer.md | <verified binding / variant> |
| test_engineer | .codex/agents/test_engineer.toml | gpt-6.2-sol / high | .kimi-code/agents/test-engineer.md | <verified binding / effort> | .kilo/agents/test_engineer.md | <verified binding / variant> |
| code_reviewer | .codex/agents/code_reviewer.toml | gpt-6.2-sol / high | .kimi-code/agents/code-reviewer.md | <verified binding / effort> | .kilo/agents/code_reviewer.md | <verified binding / variant> |
| deep_debugger | .codex/agents/deep_debugger.toml | gpt-6.2-astra / xhigh | .kimi-code/agents/deep-debugger.md | <verified binding / effort> | .kilo/agents/deep_debugger.md | <verified binding / variant> |
| reference_analyst | .codex/agents/reference_analyst.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/reference-analyst.md | <verified binding / effort> | .kilo/agents/reference_analyst.md | <verified binding / variant> |
| modeler_3d | .codex/agents/modeler_3d.toml | gpt-6.2-sol / high | .kimi-code/agents/modeler-3d.md | <verified binding / effort> | .kilo/agents/modeler_3d.md | <verified binding / variant> |
| model_reviewer_3d | .codex/agents/model_reviewer_3d.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/model-reviewer-3d.md | <verified binding / effort> | .kilo/agents/model_reviewer_3d.md | <verified binding / variant> |
| mechanical_reviewer | .codex/agents/mechanical_reviewer.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/mechanical-reviewer.md | <verified binding / effort> | .kilo/agents/mechanical_reviewer.md | <verified binding / variant> |
| eskd_reviewer | .codex/agents/eskd_reviewer.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/eskd-reviewer.md | <verified binding / effort> | .kilo/agents/eskd_reviewer.md | <verified binding / variant> |
| gameplay_reviewer | .codex/agents/gameplay_reviewer.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/gameplay-reviewer.md | <verified binding / effort> | .kilo/agents/gameplay_reviewer.md | <verified binding / variant> |
| simulation_reviewer | .codex/agents/simulation_reviewer.toml | gpt-6.2-sol / xhigh | .kimi-code/agents/simulation-reviewer.md | <verified binding / effort> | .kilo/agents/simulation_reviewer.md | <verified binding / variant> |
| game_asset_integrator | .codex/agents/game_asset_integrator.toml | gpt-6.2-sol / high | .kimi-code/agents/game-asset-integrator.md | <verified binding / effort> | .kilo/agents/game_asset_integrator.md | <verified binding / variant> |

Remove unused role rows and bindings for clients not explicitly in Delegated clients; retain a verified binding for each selected role in every client where delegation is enabled. Runtime adapter limitations are blockers, not permission to change selection.

### Independent Asset Validation

Optional. Keep the applicable fields only. Review depth may also be selected for software reviews. Without these selections retain the usual risk-based checks. For each scope use the minimum coverage and isolation rules in `subagent_coordination.md`. A count is a positive integer of independent assignments per applicable stage and revision. It cannot lower a depth minimum.

- Review scope: `<deliverable, domain, stage, revision criteria, required roles and specific risks>`
- Review depth: `<standard / enhanced / critical>`
- Independent source analyses: `<count>`
- Independent dimensional estimates: `<count>`
- Independent full model reviews: `<count>`
- Independent drawing reviews: `<count>`
- Alternative verification methods: `<required where feasible / chosen methods and evidence>`
- Reconstruction from delivered documentation: `<required / not required>`
- Reconstruction inputs: `<drawings only / drawings and approved original references>`
- Reconstruction isolation: `<required, specify verified boundary, permitted inputs and authorized B output>`
- Comparison criteria: `<neutral method and tolerances, uncertainty and unresolved evidence policy>`
- Maximum critical review rounds: `<positive integer, default 3, subject to user limit>`
- Stop on clean review: `true`

For a required reconstruction specify one input mode and isolation. Keep A-derived values and expected answers out of the modeler’s project profile and automatic context. The PRIMARY checks mandatory instructions for disclosure before dispatch. Missing prerequisites block that claim. Never infer output permissions from these fields. Review depth controls independent coverage within a round. The round limit controls correction cycles.

### Delegation And Ownership

- `.agents/rules/subagent_coordination.md` is mandatory when subagents are enabled, even if not listed in Active Rules. Load it before delegation; a missing copy blocks delegation. Send a bounded task packet with only permitted current evidence, excluding predecessor conclusions for independent asset reviews and always excluding parent chat. The primary verifies that copied roles, rules and this profile agree on the handoff contract before dispatch, assigns unique report paths only for authorized local publication; each subagent publishes its own completed report when local persistence applies, and the primary alone validates and indexes results and publishes canonical decisions.
- Before delegating a scoped code-change workflow, the primary decides whether architecture is needed, records the Architecture Gate state and dependencies, determines required test/review roles based on risk and the active project policy, and verifies allowed side effects. Spawn only relevant agents. The gate applies to the PRIMARY as well as all downstream agents.
- Every assignment contains original user requirements (the neutral excerpt under `request_routing.md` for blind assessments and isolated control builds), authorized scope, verified baseline, applicable project rules/skills, selected model/effort and verified client/native role binding, unique task/assignment/stage/logical report identity, effective persistence mode/authorization, file ownership, safe commands and expected result. The identity is independent of the transport; only authorized local publication gets an assigned disk path. Both returned full reports and publication receipts echo the assigned identity and actual mode per subagent_coordination.md. When architects are selected, downstream assignments additionally require the current approved Architecture Handoff. For blind asset assessments, blind reviews by `gameplay_reviewer` or `simulation_reviewer` and isolated control builds only, the PRIMARY verifies the complete handoff and any required DBA evidence and transmits just the verified gate details and binding contracts specified by `subagent_coordination.md`. Do not send the approval documents to those specialists. No role file or subagent delegation can widen request_routing.md permissions.
- The PRIMARY distinguishes requested behavior, necessary safeguards for verified requirements/contracts/invariants, and optional enhancements. Trace material requested behavior to the user's request; require a credible failure and examination of the smallest sufficient alternative only for additional behavior claimed necessary. Do not turn risk analysis or a subagent recommendation into an authorized feature. This check applies with Architecture Gate NOT_REQUIRED as well as APPROVED.
- Read-only codebase/docs research and neutral diagnosis may support architects while the gate is closed. No downstream implementation plan, test scenario matrix, prototype, code/test change or acceptance can be initiated before APPROVED for the affected scope.
- Implementation and test file ownership must be disjoint where agents work concurrently. Read-only role instructions are not independent technical sandboxes; stop conflicting writers and verify workspace state.

### Database Architecture Specialist Review (When Role Is Selected)

- Selection is explicit in `Selected roles`; the mere presence of a native database architect definition does not activate it. When selected, the PRIMARY assesses every data-impacting code/test assignment BEFORE downstream data design or changes and records the scoped `db_assessment_status`. For tasks with no data-impact, record `NOT_REQUIRED` without delegating. A small, proven low-risk read-query/ORM change may also be `NOT_REQUIRED` with a factual reason.
- DBA review is REQUIRED for material persisted data contracts or schema evolution, existing-data migration/backfill/deletion, integrity/isolation/transaction changes, multi-tenant/privacy/retention boundaries, substantial production-scale query/index/partition impact, replication/sharding/backup/recovery, or cross-service data/event consistency. These are risk/impact triggers, not keyword matches: describe actual affected data, consumers and material hazards. Do not call the DBA for every ordinary SQLAlchemy operation.
- On material DATABASE ARCHITECTURE redesign, the PRIMARY appoints BOTH existing system architects and sets Architecture Gate PENDING; if either required role/model is not selected or unavailable, report BLOCKED for the affected scope instead of silently substituting another role. DBA is an independent subject-matter reviewer, not a third universal architect. The primary may choose Architecture Gate NOT_REQUIRED for a proven bounded non-architectural database fix, but a required specialist review must still be satisfied before affected code/test writes or acceptance.
- `db_assessment_status`: `NOT_REQUIRED` (scoped, reason recorded), `PENDING` (required assessment not completed), `CLEAR` (no unresolved supported blockers for the exact reviewed candidate/scope), `CHANGES_REQUIRED` (actionable evidence-backed issues), `BLOCKED` (missing critical evidence/required role), `STALE` (candidate, requirements or material data baseline changed). Only the PRIMARY tracks status. This is a specialist prerequisite, NOT an independent Architecture Gate or a third endorsement.
- For material architectural changes, DBA provides initial verified facts, invariants, risks and unknowns to BOTH architects equally BEFORE their independent first proposals; do not present a preferred DBA design as mandatory or relay the other architect's draft. After peer critique, the PRIMARY supplies the COMPLETE immutable canonical candidate with `candidate_revision` to a NEW DBA thread for final review. When mandatory, only CLEAR tied to that exact candidate and relevant data baseline permits both-architect final endorsement/primary APPROVED. DBA cannot independently grant APPROVED or override user authorization.
- CHANGES_REQUIRED requires a corrected candidate or an evidence-grounded refutation, verified through a new scoped specialist review; BLOCKED and STALE do not count as CLEAR. Pending or stale required assessment blocks ONLY affected downstream implementation planning, code/test edits, test execution and acceptance, even if Architecture Gate is otherwise NOT_REQUIRED/APPROVED. Authorized read-only fact gathering and system architecture options remain permitted subject to the existing Architecture Gate. Preserve unrelated authorized independent work. An implementation that precisely follows an already reviewed data contract does not by itself stale the design-level CLEAR; newly discovered conditions or deviations must be reassessed and actual code/migration behavior still needs separate validation. Missing configured mandatory role/model is reported as a blocker, never silently waived.
- DBA does not write schema/code/tests, issue live SQL or execute migration/benchmark/restore. The implementers own explicitly assigned changes, the independent test engineer derives its own scenarios from original requirements and verified contracts, and the PRIMARY integrates the current DBA assessment into Architecture Handoff and final validation where applicable.

### Completed Subagent Reports And Local Handoffs

- The primary verifies each role's complete REQUIRED REPORT / REQUIRED HANDOFF against the fresh invocation, logical task/assignment/stage/report identity, role, effective persistence mode, scope, evidence, architecture version and code/test or asset snapshot. Validate in-session reports directly from the correlated result; local receipts require the independently verified complete file. Pass only permitted current relevant predecessor reports or verified exact paths to downstream fresh agents. Withhold reports during blind review.
- Use in-session reports by default, without handoff directories, Git exclusion or index prerequisites. When `local-ephemeral` is selected and the current request/routing gate permits the narrow local surface, each subagent MUST publish its complete versioned report at its exclusively assigned `.agent-handoffs/<task_scope_id>/` path, creating missing safe root/task/stage directories as needed, and return a bounded receipt to the primary. This includes read-only specialists in the authorized implementation workflow, not read-only user requests. The primary owns `index.md` and canonical decisions, verifies publication before dependent dispatch and reconciles reports before final acceptance. Explicitly report any fallback to complete in-session reports, including failure to update the verified index even if individual reports were published. Do not imply permission to create other task notes, Obsidian entries, worktrees or Git commits.
- Reports and indexes are secondary evidence, not an authority: old/stale reports cannot satisfy Architecture Gate, independent tester acceptance or review. Follow `.agents/rules/subagent_coordination.md` for publication, provenance, safety and compaction recovery.

### Architecture Gate — Primary-Agent Orchestration

Architecture Gate is an instruction-level ordering policy, not a built-in client lock or a grant of permissions. The primary agent owns authoritative scope-specific state and its transitions.

| Architecture state | Meaning | Permitted work |
| --- | --- | --- |
| NOT_REQUIRED | The primary explicitly did not appoint architects for this scoped task. | Normal authorized implementation, testing and review, subject to reassessment on a scope change. |
| PENDING | Both architects were appointed, even mid-task; there is no approved design. | Authorized read-only evidence gathering and architect design/critique only; affected downstream work stops. |
| APPROVED | Both architects endorsed the SAME canonical final proposal revision; the primary approved the current Architecture Handoff. | Authorized downstream work bound to its decision_version. |
| REOPENED | Verified facts/changed requirements show the approved DESIGN needs reassessment. | Pause affected downstream work; two architects reassess with read-only evidence support. |
| BLOCKED | Required architectural consensus, evidence, requirements, model or tool are unavailable. | Report the architectural blocker; do not proceed with affected downstream work. |

**Opening, pausing and approving**

1. PENDING applies immediately on architect appointment. The primary coordinates interruption of affected running agent turns/commands, waits for actual completion/acknowledgment where supported, then inspects in-flight work and partial changes. A request to stop does not prove a quiescent workspace. If pause cannot be verified, keep affected writes and acceptance blocked and report the uncertainty. Preserve unrelated changes.
2. Architects independently study the SAME verified request before viewing each other's designs. After exchanging critiques, the primary circulates one identical, canonical final design revision (exact content and revision identifier) to both. Require explicit endorsement of that specific revision by EACH architect. Different drafts, silence or the deep_debugger's opinion cannot substitute for both approvals.
3. Before that approval, when a mandatory DBA assessment applies, verify CLEAR refers to the identical canonical final candidate and still-matching data baseline; an initial assessment or DBA CLEAR for another revision is insufficient. Before marking APPROVED, the primary also checks the canonical candidate for material new behavior without requirement/contract provenance or a justified necessary safeguard. If any addition is ungrounded, withhold approval: obtain an explicit user scope decision, or remove the addition and obtain BOTH architects' endorsements of the NEW canonical revision (and a matching DBA CLEAR where mandatory). Only then may the primary independently verify scope, evidence, user request and active policies, mark APPROVED, and issue an Architecture Handoff with task_scope_id; unique decision_version for the scoped task; relevant requirement and repository baseline; immutable final design and both endorsements; primary approval; contracts, ownership boundaries and invariants; known risks/alternatives; mandatory validation/review obligations; and affected paths, fixtures, state and resource dependencies. A revised handoff identifies which decision_version it supersedes.
4. The primary maintains exactly one authoritative CURRENT architecture state per scoped task and, only when APPROVED, a current approved handoff in the active task/session context or an already authorized persistent context, with recoverable references. This requirement does NOT itself authorize new repo files, Obsidian records or remote updates; use only the separately resolved local handoff surface where applicable. After context compression/resumption, independently recover current gate state and scope; for APPROVED also recover the applicable canonical decision, both endorsements, primary approval and decision_version. For NOT_REQUIRED verify only the explicit no-architect decision and ongoing authorization, not a nonexistent handoff. If they cannot be verified, stop and reacquire evidence/approval, never manufacture it.
5. Within a single authorized review scope, independent readers may inspect the same frozen inputs concurrently when the adapter permits it, no operation mutates shared state and reports are isolated. Serialize live inspection. Scope-level parallel work is allowed only after verifying that files, tests, fixtures, internal/public contracts and external state/resource ownership do not overlap. Splitting or renaming tasks does not bypass a closed gate. On any uncertain shared boundary, pause all affected writers but allow unrelated verified-independent work under original authorization.

**Defects, status separation and reopening**

- Distinguish a *correct design implemented incorrectly* (IMPLEMENTATION defect, fix via implementer, architecture stays APPROVED) from a *design that cannot meet verified requirements/invariants even if implemented correctly* (ARCHITECTURAL defect, reopen affected scopes and return to BOTH architects). A test failure or contract violation alone does not establish an invalid design. If cause is ambiguous, pause affected writes for bounded read-only investigation; do not reopen architecture reflexively.
- An incorrect test remains the test engineer's responsibility; an unavailable/unsafe test environment is testing_status=BLOCKED. Neither requires architectural reopening. Architecture state and testing_status, review_status and implementation_status are independent; architecture APPROVED can coexist with testing BLOCKED or NOT_ACCEPTED.
- Reopening invalidates only affected prior architecture-dependent acceptance/review. Safely pause in-flight downstream work as in PENDING. Following a new identical design revision endorsed by both architects and approved by the primary, issue a NEW decision_version and rerun affected tests/review. If reconciliation fails, set architecture BLOCKED with the reason; never downgrade PENDING/REOPENED/BLOCKED to NOT_REQUIRED merely to evade an uncompleted approval.
- If user requirements change scope, independently reapply request_routing.md and update the dependency map; do not carry prior authorization or architecture approval into newly affected scopes without verification. An approved architecture never expands side-effect permissions.

### Two-Architect Workflow

1. Assign architect_stability and architect_evolution the same scope/evidence and obtain two read-only independent proposals before peer exchange.
2. Relay substantive critiques both ways; ask each architect to test counterarguments. Limit to three productive critique/revision rounds before a factual escalation to deep_debugger or reporting a blocker.
3. Circulate an immutable final candidate design revision to BOTH architects. Obtain two explicit endorsements referencing that precise candidate, not another draft or a loose summary.
4. The primary checks the final candidate and approvals, issues its versioned Architecture Handoff and explicitly marks APPROVED. Otherwise the architecture gate remains closed.

### Implementer–Tester Acceptance Loop

This loop begins after a verified NOT_REQUIRED or APPROVED decision for the scope. The test engineer does not design scenarios before appointed architects complete their approval.

1. The primary supplies both agents the original requirements and, if applicable, current Architecture Handoff, owned paths, allowed test environment and acceptance criteria. The tester independently derives positive/negative and risk-specific hypotheses from user requirements; the approved architecture adds contract/concurrency/error coverage without overruling requirements.
2. The implementer modifies only owned paths and returns an identified revision; the tester designs tests in separately owned files. Their independent work may overlap after architecture approval, but final acceptance requires an unchanged code/test validation snapshot.
3. Classify failures before returning them: a code bug under a valid design goes to implementer; wrong assertion/fixture goes to test engineer with evidence; unsafe/unavailable environment sets testing_status=BLOCKED; a verified defect in the design itself reopens the affected architecture. If the cause is unknown, pause affected writes for read-only triage, not automatic architectural redesign.
4. After each implementation correction, the test engineer reruns the failed scenario and affected regressions on a new identified snapshot. Incorrect owned tests may be corrected only with evidence of the intended requirement. Repeat only while progress or new evidence exists; otherwise report a blocker rather than weakening expectations or looping indefinitely.
5. Independent tester ACCEPTED applies only to a stable snapshot and current decision_version (or NOT_REQUIRED) with all required risk-relevant positive/negative and regression checks actually performed. Any unperformed mandatory check is NOT_ACCEPTED or testing BLOCKED with an explicit reason. Do not imply global task acceptance from a passing individual test.
6. When assigned or project-required, code_reviewer reviews the current snapshot independently. The primary owns final validation and cannot accept while required test, review or project checks are failing, blocked or stale.

### Validation Gate — Stable Snapshot And Final Acceptance

- Before final checks the primary identifies the exact validation snapshot: architecture scope/version or NOT_REQUIRED; code and test revision; all relevant modified/untracked source, test, fixture and configuration files; and safe environment and test input conditions. A Git commit SHA is sufficient only for committed material; uncommitted inputs need their own verified identity. Do NOT require a commit or create one automatically.
- Test authoring finishes before final acceptance verification. While final checks run, prohibit edits to relevant source, tests, fixtures and config or use a separately authorized isolated worktree. Verify these inputs stayed stable. Generated runtime output can appear only in authorized locations and does not define source identity. An unstable or unverified snapshot means validation INCONCLUSIVE/BLOCKED, never ACCEPTED.
- Where required, the PRIMARY also verifies the current scoped DBA assessment and its constraints against the validation snapshot; the assessment is not a substitute for test/review, and changes invalidating DB contracts require reassessment. Evidence from test_engineer and code_reviewer is tied to the checked snapshot and architecture decision_version, with exact commands/results and coverage gaps. After a material change, invalidate and repeat affected checks/review on a new snapshot. Avoid unnecessary full reruns only when impact is verified.
- The primary explicitly determines independent testing/review requirements BEFORE work based on risk and the active project's validation policy. Complex, high-impact or security-sensitive code defaults to independent tester and reviewer; a genuinely bounded low-risk fix may omit an additional agent with a documented reason, without skipping required project tests. Unavailable required roles/models or environments are reported as blockers, never silently waived.
- Testing status (NOT_STARTED/IN_PROGRESS/ACCEPTED/NOT_ACCEPTED/BLOCKED) is distinct from architecture state (NOT_REQUIRED/PENDING/APPROVED/REOPENED/BLOCKED) and independent review status. Overall task completion requires a valid architecture gate, current evidence of any required tester/reviewer approval, and successful mandatory project checks.

### Agent Thread And Workspace Lifecycle

- Respect the active client's limit for open subagent threads. Wait for results or close completed threads where supported; start EVERY new assignment in a newly spawned, no-history thread. Never reuse or resume prior assignment contexts for corrections, critique rounds or reviews. Closing threads never proves task acceptance; preserve their evidence first. Unavailable model/effort or thread capacity is a reported blocker, not permission for silent role substitution.
- Subagents may share the parent's environment and inherited permissions; verify actual runtime isolation. Across separate agent sessions, verify file/test/fixture/branch and background-command ownership; prefer separately authorized worktrees or explicit single-writer coordination. Never create a worktree automatically. If safe independence cannot be established, prevent overlapping writes.
- After compaction/resumption revalidate the current authorized task, explicit gate state, applicable handoff only for APPROVED, scope, active threads, stable snapshot (if any) and permissions. A stale subagent response is not authoritative; when verification fails, continue only authorized read-only inspection until reconciled.

## Active Stack Profiles

List only profiles active in this repository.

Selection examples:

- `c-core`
- `c-concurrency`
- `c-testing`
- `c-build`
- `cmake-core`
- `c-style`
- `cpp-core`
- `cpp-20`
- `cpp-style`
- `cpp-cmake`
- `cpp-testing`
- `cpp-http-client`
- `qt-core`
- `qt-http-client`
- `qt-widgets`
- `qt-testing`
- `qt-quick-qml`
- `go-core`
- `go-cgo`
- `go-testing`
- `go-observability`
- `go-security`
- `go-http-client`
- `go-local-cache`
- `go-nats-kv-cache`
- `go-huma-v2`
- `go-gorm`
- `go-gorm-sqlite-goose`
- `python-core`
- `python-testing`
- `python-service-e2e-testing`
- `python-fastapi`
- `python-cashews-cache`
- `python-nats-kv-cache`
- `java-core`
- `java-25`
- `java-concurrency`
- `java-testing`
- `java-quality`
- `java-security`
- `java-library-api`
- `java-service-e2e-testing`
- `jvm-diagnostics`
- `gradle-core`
- `java-gradle`
- `gradle-publishing`
- `jvm-proguard`
- `spring-framework`
- `spring-boot`
- `spring-boot-testing`
- `spring-mvc`
- `spring-webflux`
- `spring-security`
- `java-rest-openapi`
- `java-http-client`
- `java-vertx`
- `java-netty`
- `java-data-contracts`
- `java-config`
- `java-sql`
- `spring-jdbc`
- `spring-data-jpa`
- `java-ebean`
- `java-redis`
- `java-cache`
- `java-messaging`
- `java-kafka`
- `spring-kafka`
- `java-nats-jetstream`
- `java-resilience`
- `java-observability`
- `java-s3`
- `kotlin-core`
- `kotlin-coroutines`
- `kotlin-flow`
- `kotlin-testing`
- `android-core`
- `android-gradle`
- `android-compose`
- `android-ui-ux`
- `android-testing`
- `android-ndk-jni`
- `android-vpn`
- `android-security`
- `network-core`
- `network-dataplane`
- `ipsec-strongswan`
- `lwip-expert`
- `wireguard-go`
- `network-bgp`
- `gvisor-netstack`
- `network-dns`
- `network-testing`
- `csharp-core`
- `csharp-style`
- `unity-core`
- `unity-editor`
- `unity-testing`
- `unity-cli`
- `game-design`
- `game-economy`
- `game-level-design`
- `game-playtesting`
- `game-accessibility`
- `game-audio`
- `game-vfx`
- `simulation-core`
- `simulation-validation`
- `vehicle-dynamics`
- `tire-dynamics`
- `powertrain-simulation`
- `terrain-simulation`
- `unreal-core`
- `unreal-build`
- `unreal-cpp`
- `unreal-gameplay`
- `unreal-editor`
- `unreal-blueprints`
- `unreal-testing`
- `unreal-mcp`
- `unreal-networking`
- `unreal-gas`
- `unreal-ui`
- `unreal-rendering`
- `unreal-animation`
- `unreal-physics`
- `unreal-ai`
- `unreal-world`
- `unreal-performance`
- `blender-core`
- `blender-modeling`
- `mechanical-geometry`
- `reference-reconstruction`
- `camera-geometry`
- `photogrammetric-meshing`
- `image-based-model-fitting`
- `blender-hard-surface`
- `mechanical-cad`
- `mechanical-assemblies`
- `eskd-drawings`
- `blender-materials-texturing`
- `blender-rigging-animation`
- `blender-mcp`
- `blender-unity`
- `blender-unreal`
- `typescript-core`
- `typescript-jest-testing`
- `eslint-typescript`
- `prettier-formatting`
- `nodejs-service-e2e-testing`
- `fastify`
- `node-red-contrib`
- `node-red-contrib-testing`
- `vue3-typescript-vite`
- `vue-svg-graphics`
- `vue-router`
- `pinia`
- `vueuse`
- `vitest-vue-testing`
- `vue-router-testing`
- `pinia-testing`
- `vueuse-testing`
- `vue-playwright-e2e-testing`
- `css`
- `css-animation`
- `tailwind-css`
- `scss`
- `ui-ux-validation`
- `playwright-ui-validation-mcp`
- `obsidian-mcp-core`
- `obsidian-llm-wiki`
- `obsidian-taskbook`
- `jira-data-center`

Active profiles for this project:

- `<active profile list>`

## Active Rules

The routing rule is mandatory and is not part of the optional rule selection.

- Required routing rule: `.agents/rules/request_routing.md`

The conditional dependency validator is a bootstrap support file, not an optional active rule. Copy `.agents/rules/material_dependencies.md` whenever any selected artifact declares hard dependencies.

List only additional rule files active in this project.

- Optional core rules: `<source_code_hygiene.md / none / other>`
- Code comment quality rule: `<code_comment_quality.md / none>` (select together with `code-comment-quality`)
- Git rules: `<git.md / none>`
- CMake rules: `<cmake_core.md / none>`
- C rules: `<c_core.md / c_concurrency.md / c_testing.md / c_build.md / c_style.md / none>`
- C++ rules: `<cpp_core.md / cpp_20.md / cpp_style.md / cpp_cmake.md / cpp_testing.md / cpp_http_client.md / none>`
- Qt 6 rules: `<qt_core.md / qt_http_client.md / qt_widgets.md / qt_testing.md / qt_quick_qml.md / none>`
- Go rules: `<go_core.md / go_cgo.md / go_testing.md / go_observability.md / go_security.md / go_http_client.md / go_local_cache.md / go_nats_kv_cache.md / go_huma_v2.md / go_gorm.md / go_gorm_sqlite_goose.md / none>`
- Python/backend rules: `<python_fastapi.md / python_cashews_cache.md / python_nats_kv_cache.md / none>`
- Formatting/linting rules: `<csharp_style.md / prettier_formatting.md / eslint_typescript.md / none>`
- Java and JVM rules: `<java_core.md / java_25.md / java_concurrency.md / java_testing.md / java_quality.md / java_security.md / java_library_api.md / java_service_e2e_testing.md / jvm_diagnostics.md / none>`
- Gradle and packaging rules: `<gradle_core.md / java_gradle.md / gradle_publishing.md / jvm_proguard.md / none>`
- Spring rules: `<spring_framework.md / spring_boot.md / spring_boot_testing.md / spring_mvc.md / spring_webflux.md / spring_security.md / none>`
- Java HTTP and transport rules: `<java_rest_openapi.md / java_http_client.md / java_vertx.md / java_netty.md / none>`
- Java configuration and contracts rules: `<java_data_contracts.md / java_config.md / none>`
- Java persistence and cache rules: `<java_sql.md / spring_jdbc.md / spring_data_jpa.md / java_ebean.md / java_redis.md / java_cache.md / none>`
- Java messaging rules: `<java_messaging.md / java_kafka.md / spring_kafka.md / java_nats_jetstream.md / none>`
- Java resilience and operations rules: `<java_resilience.md / java_observability.md / java_s3.md / none>`
- Kotlin rules: `<kotlin_core.md / kotlin_coroutines.md / kotlin_flow.md / kotlin_testing.md / none>`
- Android rules: `<android_core.md / android_gradle.md / android_compose.md / android_ui_ux.md / android_testing.md / android_ndk_jni.md / android_vpn.md / android_security.md / none>`
- Network rules: `<network_core.md / network_dataplane.md / ipsec_strongswan.md / lwip_expert.md / wireguard_go.md / network_bgp.md / gvisor_netstack.md / network_dns.md / network_testing.md / none>`
- Language rules: `<csharp_core.md / typescript_core.md / typescript_jest_testing.md / none / other>`
- Game/engine rules: `<unity_core.md / unity_editor.md / unity_testing.md / unity_cli.md / none>`
- Game development rules: `<game_design.md / game_economy.md / game_level_design.md / game_playtesting.md / game_accessibility.md / game_audio.md / game_vfx.md / none>`
- Simulation rules: `<simulation_core.md / simulation_validation.md / vehicle_dynamics.md / tire_dynamics.md / powertrain_simulation.md / terrain_simulation.md / none>`
- Unreal Engine rules: `<unreal_core.md / unreal_build.md / unreal_cpp.md / unreal_gameplay.md / unreal_editor.md / unreal_blueprints.md / unreal_testing.md / unreal_mcp.md / unreal_networking.md / unreal_gas.md / unreal_ui.md / unreal_rendering.md / unreal_animation.md / unreal_physics.md / unreal_ai.md / unreal_world.md / unreal_performance.md / none>`
- DCC/asset rules: `<blender_core.md / blender_modeling.md / blender_materials_texturing.md / blender_rigging_animation.md / blender_mcp.md / blender_unity.md / blender_unreal.md / none>`
- Mechanical and drawing rules: `<mechanical_geometry.md / reference_reconstruction.md / camera_geometry.md / photogrammetric_meshing.md / image_based_model_fitting.md / blender_hard_surface.md / mechanical_cad.md / mechanical_assemblies.md / eskd_drawings.md / none>`
- Framework rules: `<fastify.md / vue3_typescript_vite.md / vue_svg_graphics.md / vue_router.md / pinia.md / vueuse.md / none / other>`
- Node-RED rules: `<node_red_contrib.md / node_red_contrib_testing.md / none>`
- Styling rules: `<css.md / css_animation.md / tailwind_css.md / scss_styling.md / none>`
- Apple design guidance rule: `<apple_design.md / none>` (requires independently selected `apple-hig-design`)
- UI/browser validation rules: `<ui_ux_validation.md / playwright_ui_validation.md / none>`
- E2E rules: `<python_service_e2e_testing.md / vue_playwright_e2e_testing.md / nodejs_service_e2e_testing.md / none>`
- Obsidian rules: `<obsidian_llm_wiki.md / obsidian_taskbook.md / none>`
- External-system rules: `<jira_data_center.md / none / other>`

## Active Skills

List only reusable skills active in this project.

- Natural-language code prose audit: `<comment-language-audit / none>`
- Code comment quality skill: `<code-comment-quality / none>` (select together with `code_comment_quality.md`)
- CMake skills: `<cmake-core / none>`
- C skills: `<c-core / c-concurrency / c-testing / c-build / c-style / none>`
- C++ skills: `<cpp-core / cpp-20 / cpp-style / cpp-cmake / cpp-testing / cpp-http-client / none>`
- Qt 6 skills: `<qt-core / qt-http-client / qt-widgets / qt-testing / qt-quick-qml / none>`
- Go skills: `<go-core / go-cgo / go-testing / go-observability / go-security / go-http-client / go-local-cache / go-nats-kv-cache / go-huma-v2 / go-gorm / go-gorm-sqlite-goose / none>`
- Python skills: `<python-core / python-testing / python-fastapi-expert / python-cashews-cache / python-nats-kv-cache / none / other>`
- Java and JVM skills: `<java-core / java-25 / java-concurrency / java-testing / java-quality / java-security / java-library-api / java-service-e2e-testing / jvm-diagnostics / none>`
- Gradle and packaging skills: `<gradle-core / java-gradle / gradle-publishing / jvm-proguard / none>`
- Spring skills: `<spring-framework / spring-boot / spring-boot-testing / spring-mvc / spring-webflux / spring-security / none>`
- Java HTTP and transport skills: `<java-rest-openapi / java-http-client / java-vertx / java-netty / none>`
- Java configuration and contracts skills: `<java-data-contracts / java-config / none>`
- Java persistence and cache skills: `<java-sql / spring-jdbc / spring-data-jpa / java-ebean / java-redis / java-cache / none>`
- Java messaging skills: `<java-messaging / java-kafka / spring-kafka / java-nats-jetstream / none>`
- Java resilience and operations skills: `<java-resilience / java-observability / java-s3 / none>`
- Kotlin skills: `<kotlin-core / kotlin-coroutines / kotlin-flow / kotlin-testing / none>`
- Android skills: `<android-core / android-gradle / android-compose / android-ui-ux / android-testing / android-ndk-jni / android-vpn / android-security / none>`
- Network skills: `<network-core / network-dataplane / ipsec-strongswan / lwip-expert / wireguard-go / network-bgp / gvisor-netstack / network-dns / network-testing / none>`
- Language skills: `<csharp-core / typescript-core / typescript-jest-testing / none / other>`
- Formatting/linting skills: `<csharp-style / prettier-formatting / eslint-typescript / none>`
- Game/engine skills: `<unity-core / unity-editor / unity-testing / unity-cli / none>`
- Game development skills: `<game-design / game-economy / game-level-design / game-playtesting / game-accessibility / game-audio / game-vfx / none>`
- Simulation skills: `<simulation-core / simulation-validation / vehicle-dynamics / tire-dynamics / powertrain-simulation / terrain-simulation / none>`
- Unreal Engine skills: `<unreal-core / unreal-build / unreal-cpp / unreal-gameplay / unreal-editor / unreal-blueprints / unreal-testing / unreal-mcp / unreal-networking / unreal-gas / unreal-ui / unreal-rendering / unreal-animation / unreal-physics / unreal-ai / unreal-world / unreal-performance / none>`
- DCC/asset skills: `<blender-core / blender-modeling / blender-materials-texturing / blender-rigging-animation / blender-mcp / blender-unity / blender-unreal / none>`
- Mechanical and drawing skills: `<mechanical-geometry / reference-reconstruction / camera-geometry / photogrammetric-meshing / image-based-model-fitting / blender-hard-surface / mechanical-cad / mechanical-assemblies / eskd-drawings / none>`
- Framework skills: `<fastify-expert / vue3-typescript-vite-expert / vue-svg-graphics-expert / vue-router-expert / pinia-expert / vueuse-expert / none>`
- Node-RED skills: `<node-red-contrib-expert / node-red-contrib-testing / none>`
- Styling skills: `<css-expert / css-animation-expert / tailwind-expert / scss-expert / none>`
- Apple design guidance skill: `<apple-hig-design / none>`
- UI/browser validation skills: `<ui-ux-review / playwright-ui-checks-mcp / none>`
- E2E skills: `<python-service-e2e-testing / vue-playwright-e2e-testing / nodejs-service-e2e-testing / none>`
- Database skills: `<python-sqlalchemy-core / python-sqlalchemy-sqlite / python-sqlalchemy-mysql / none / other>`
- HTTP/client skills: `<python-httpx-client / none / other>`
- Security skills: `<python-backend-security / none / other>`
- Obsidian skills: `<obsidian-mcp-core / obsidian-llm-wiki / obsidian-taskbook / none>`
- External-system skills: `<jira-data-center / none / other>`

The recommended code-documentation quality pair for projects with agent-authored source is `.agents/rules/code_comment_quality.md` and `code-comment-quality`. If selected, list **both** independently above; their declared mutual hard dependency requires `material_dependencies.md`. The pair **requires documentation of every authored function/method, field, constant and variable within affected definitions**, including local/loop bindings, with sufficient, human-readable content. Variable groups must explicitly name and explain each binding. `comment-language-audit` is a separate optional language check. Do not treat the template, this recommendation, or file presence as automatic activation; existing target projects require their own explicit profile update.

Apple design guidance is a framework-neutral design overlay, optional except where an active material explicitly requires it (android-ui-ux). Activate `apple-hig-design` only through its exact `Active Skills` entry. If `apple_design.md` is selected in `Active Rules`, also select `apple-hig-design` independently and copy `.agents/rules/material_dependencies.md`. The skill can be used without the rule. Neither frontend stack selection nor file presence activates these materials. Preserve the approved design system and applicable accessibility requirements; other UI, styling, and browser-validation overlays remain independently selected.

## Build And Validation Commands

Use only project-declared commands.

- Command source of truth: `<AGENT_PROJECT.md / package scripts / pyproject.toml / Makefile / task runner / none>`
- Tool executable policy: `<project venv / package-manager scripts / global tools allowed / project-specific / none>`
- Install dependencies: `<command or none>`
- Format: `<command or none>`
- Format check: `<command or none>`
- Lint: `<command or none>`
- Type check / static analysis: `<command or none>`
- CMake configure/build/test/install/package verification: <existing commands, exact source/binary dirs, target/configuration, matrix and permitted effects / none>
- C configured toolchain/build verification: <compiler + per-TU dialect/target/config commands / none>
- C active VS Code diagnostic provider: <selected provider and reachable interface or saved-file CLI fallback / unavailable>
- C compiler/clangd/static analyzer checks: <selected versions, C-applicable checks, compilation context and commands / none>
- C native test runner: <targeted and required broader suites + build config / none>
- C sanitizer/fuzz/coverage checks (when selected): <supported separate configurations, limits, commands and scope / none>
- C formatter check (when selected): <version + approved touched-file/range command / none>
- C++ configured toolchain/build verification: `<compiler + standard + target/build preset commands / none>`
- C++20 checks when selected: `<existing commands for affected targets and supported consumers in their declared modes / none>`
- C++ active VS Code diagnostic provider: `<selected provider and reachable LSP/API or saved-file CLI fallback / unavailable>`
- C++ clangd diagnostics (when selected): `<verified workspace LSP scope or approved clangd --check command + compilation context / none>`
- C++ clang-tidy/static analyzers: `<selected checks, compile DB/build context, affected target commands / none>`
- C++ clang-format check: `<installed version + approved touched-file/line check / none>`
- C++ CTest/native test runner: `<configured targeted and required broad suite commands + build configuration / none>`
- C++ sanitizer builds/tests: `<selected ASan/UBSan/TSan/LSan supported configuration + command / none>`
- C++ coverage/benchmark commands: `<toolchain/metric/source scope/commands / none>`
- C++ outgoing HTTP checks (when selected): `<project's existing client/transport test commands + build config / none>`
- Qt Network/HTTP2/SSE checks (when selected): `<Qt Network fixture + actual protocol / SSE parser/reconnect tests / none>`
- Qt Clazy checks: `<configured compatible checks and compile context / none>`
- Qt Test/GUI test commands: `<registered Qt Test runner + platform/display constraints / none>`
- Qt QML tools: `<configured qmllint/qmlls/qmlformat/Quick Test commands / none>`
- Go module/toolchain verification: `<commands or none>`
- Go vet/static checks: `<commands or none>`
- Go gopls diagnostics (when selected): `<verified connected MCP go_diagnostics + affected absolute file paths / existing LSP diagnostics / verified gopls check commands / disabled or unavailable>`
- Go approved vulnerability check: `<existing govulncheck command and scope / none>`
- Go benchmark comparisons: `<approved go test -bench target and optional benchstat / none>`
- Go PGO profile/build comparison: `<approved profile source and build commands / none>`
- Go module consistency inspection: `<supported go mod tidy -diff or alternative / none>`
- Go build matrix/CGO checks: `<declared GOOS GOARCH CGO_ENABLED commands / none>`
- Go terminal Delve debugging (optional): `<verified installed dlv + approved focused command + interactive terminal / none>`
- Go race tests: `<command or none>`
- Go local Otter cache tests/benchmarks: `<commands or none>`
- Go NATS KV disposable integration tests: `<commands and isolated environment or none>`
- Go fuzz tests (bounded): `<command or none>`
- Goose migration validation/test: `<command or none>`
- Java compilation and compatibility: `<module, compiler JDK, release, generated code, consumer and runtime checks on supported JVMs / none>`
- Gradle verification: `<approved Wrapper, project, DSL, configurations, selected tasks, integrity, cache and network policy / none>`
- Publication checks: `<isolated repository, metadata, artifact and downstream consumer commands / none>`
- JVM ProGuard checks: `<transform, archive inspection, packaged smoke tests, mapping and ReTrace fixture / none>`
- Java diagnostics: `<compiler, IDE provider and supported interface, formatter, static checks, coverage gates / unavailable or none>`
- Java verification suites: `<focused, required, contract and E2E commands, container permissions, test dependencies, cleanup / none>`
- JVM operational checks: `<approved capture, load or recovery commands, target, impact, retention and cleanup / none>`
- Kotlin effective compiler/toolchain and target compilation: `<project-defined commands + module/source set/variant / none>`
- Kotlin selected diagnostic provider: `<version + verified LSP/API or approved CLI fallback, workspace and severity / unavailable or none>`
- Kotlin static analysis and formatting: `<selected compiler/IDE/detekt/ktlint or other commands + configuration/scope / none>`
- Kotlin tests: `<selected runner + focused/required suite commands and target/source set/variant / none>`
- Kotlin concurrency/resource diagnostics (optional): `<supported tools + authorized isolated scenario/commands / none>`
- Kotlin coverage/benchmark checks (optional): `<selected tool/metric/target/commands / none>`
- Android Gradle compile/lint/manifest/dependency checks: `<actual Wrapper tasks, module, variant, diagnostics and permitted effects / none>`
- Android packaging and signing: `<APK/AAB/splits, signer/manifest/ABI inspection, artifact hashes / none>`
- Android unit/instrumentation/UI/system tests: `<runner + task/filter, variant, device serial/API/ABI, permitted install/state/cleanup / none>`
- Android emulator/physical device and Logcat checks: `<authorized AVD/serial, bounded start/readiness, runtime diagnostics and owned cleanup / none>`
- Android NDK/JNI checks: `<native build, ELF/ZIP alignment, actual 4/16 KB runtime, CheckJNI/sanitizers as applicable / none>`
- Android VPN runtime/data-path checks: `<authorized device/network/test endpoints, consent, route/DNS/leak, handover/stop scenarios / none>`
- Android security checks: `<actual release variant, authorized negative tests, threat/MASVS scope and evidence / none>`
- Unit tests: `<command or none>`
- Integration tests: `<command or none>`
- Parallel tests / pytest-xdist: `<command or none>`
- E2E tests: `<command or none>`
- UI validation / Playwright MCP workflow: `<workflow or none>`
- Build: `<command or none>`
- Postbuild / artifact assembly: `<command or none>`
- Artifact check: `<command or none>`
- Packed-package validation: `<command or none>`
- Preview/start app for browser tests: `<command or none>`
- Unity CLI discovery/status: `<command or none>`
- Unity EditMode tests: `<command or none>`
- Unity PlayMode tests: `<command or none>`
- Unity build: `<command or none>`
- UE native or plugin build: `<approved UBT/UHT route, target, configuration, SDK and diagnostics / none>`
- UE cook, stage and package: `<UAT or BuildGraph command, map and platform scope, artifacts and allowed stages / none>`
- Game content checks: `<assigned package, component references, permitted persistence checks, representative runtime or none>`
- Player evidence: `<goals, builds, controls, approved playtest process and data limits or none>`
- Simulation checks: `<approved scenarios, reference data, step and cadence sweeps, observables, limits and outputs or none>`
- UE asset and Blueprint checks: `<compile and dependency checks, validators, save and reload boundary / none>`
- UE live Editor operations: `<approved session identification, tool discovery, checks and permitted effects / none>`
- UE Low-Level Tests and Automation: `<command or Editor workflow, filter, expected scope, timeout and report / none>`
- UE functional and multiplayer runs: `<PIE, standalone, packaged or Gauntlet, maps, devices, roles and cleanup / none>`
- UE domain checks: `<input, visuals, simulation, animation, AI, generation or streaming scenarios and acceptance criteria / none>`
- UE profiling: `<trace or benchmark workflow, baseline, target hardware, channel and storage limits / none>`
- Blender version/status validation: `<command/workflow or none>`
- Blender background validation: `<approved binary, script, expected result and output locations / none>`
- Blender asset validation: `<command/workflow or none>`
- Reference alignment and independent checkpoints: `<workflow or none>`
- Mechanical dimensions, CAD rebuild and assembly motion: `<workflow or none>`
- Drawing correspondence, standards and export validation: `<workflow or none>`
- Blender export validation: `<command/workflow or none>`
- Blender MCP live validation: `<workflow or none>`
- Blender → Unity import validation: `<workflow or none>`
- Blender → Unreal Engine import validation: `<export preset and destination import or reimport checks / none>`
- Other validation: `<command or none>`

## CMake Profile

Keep only for selected CMake projects; select exact cmake_core.md + cmake-core pair. The skill can be independently selected without its rule; dependent C++ CMake materials require both. No language or framework profile is implied.

- CMake enabled: <yes/no>
- Minimum/installed CMake, policy version and preset schema: <verified versions and source paths>
- Enabled languages and affected targets: <actual languages, target graph and consumers>
- Configured generator and build configurations: <Ninja/Makefiles/Visual Studio/Xcode/Ninja Multi-Config/other + actual config names>
- Source/binary dirs and presets: <existing paths + configure/build/test/package/workflow presets when used>
- Toolchain/SDK and dependency provenance: <existing paths, host/target/ABI, approved sources/provider/offline policy>
- Compilation database/proven provider: <current compile_commands.json + target/config / alternative selected provider / unavailable>
- Configure/build/test/install/package matrix and artifact policy: <project-owned commands/paths, permitted effects and cleanup>
- Export/consumer/package validation: <existing contracts, commands / none>
- Active CMake rule/skill: <cmake_core.md + cmake-core / none>

## C Core Profile

Keep only for a verified C target. Select exact c_core.md + c-core pair for this base profile; no C++ or other language implied. When only c-core is independently selected, its optional rule is not automatically active. C23 is not a mandatory upgrade; retain verified older standards and extensions when selected.

- C enabled: <yes/no>
- Actual C standard/dialect and extensions: <C90/C99/C11/C17/C23 / verified legacy or explicitly experimental target; extension policy per target>
- Compiler, libc/SDK and source of truth: <versions + actual build/CI/commands>
- Execution environment and target: <hosted/freestanding + OS/architecture/sysroot/data model/ABI>
- Effective compilation context: <per-TU standard, defines/includes, target flags, build configuration>
- Public API/ABI and FFI: <consumers, calling convention/visibility, layout, allocator and callback lifetime / not applicable>
- Resource ownership and error policy: <allocation/release, borrowed/owned/transfer, failure and output contracts, cleanup>
- Buffer and arithmetic contracts: <units, capacities, bounds, input/error conventions, checked arithmetic availability>
- Optional language/library features: <verified threads/atomics/VLA/Annex K/other as applicable; unavailable/unknown>
- Active VS Code diagnostics/provider: <clangd/cpptools/other selected + reachable interface or saved-file CLI fallback / unavailable>
- Compiler/static analyzer checks: <project-selected versions/checks, TU context and commands / none>
- Runtime debugger (optional): <selected supported debugger + isolated approved command / none>
- Active C core rule/skill: <c_core.md + c-core / none>

## C Concurrency Profile

Keep only for exact c_concurrency.md + c-concurrency pair. Requires independently active c_core.md + c-core; no testing/build/style dependency.

- C concurrency enabled: <yes/no>
- Thread/atomic API and availability evidence: <ISO C / POSIX / Win32 / existing other + versions, feature/target/link context>
- Shared-state and lock policy: <owners, protected invariants, lock ordering, wait predicates>
- Atomic/memory ordering policy: <selected operations and ordering; proof requirements for weaker orders; lifetime/reclamation>
- Thread and callback lifecycle: <start failure, stop/wakeup, join/detach, cancellation and ownership>
- Approved concurrency validation: <commands, isolated fixtures, supported targets / none>
- Active C concurrency rule/skill: <c_concurrency.md + c-concurrency / none>

## C Testing Profile

Keep only for exact c_testing.md + c-testing pair. Requires independently active c_core.md + c-core. Concurrency-specific skill guidance requires separately active c-concurrency pair, not a mandatory dependency for synchronous testing.

- C testing enabled: <yes/no>
- Test framework/runner and registrations: <existing version/targets/fixtures>
- Test build variants and target matrix: <actual commands, configs and supported platforms>
- Isolation and failure injection: <approved fixtures, allocator/resource seams, cleanup and limits / none>
- Sanitizer configurations: <supported ASan/UBSan/TSan/LSan/MSan combos or separate builds + commands / none>
- Fuzz/coverage: <existing runner/instrumentation, bounded local target, metric/baseline and commands / none>
- Required focused/broad acceptance: <commands, snapshot identity, result policy>
- Active C testing rule/skill: <c_testing.md + c-testing / none>

## C Build Profile

Keep only for exact c_build.md + c-build pair. Requires independently active c_core.md + c-core. No particular build system implied. For CMake-specific engineering select the independent cmake_core.md + cmake-core pair; no C++ material is required for C-only targets. For CMake builds put common settings in CMake Profile and reference those settings below rather than duplicating them. When updating a previously active c-build profile using CMake, synchronize and explicitly select the CMake pair for continued CMake-specific engineering; do not add it to Make/Meson-only projects.

- C build enabled: <yes/no>
- Build system and version: <CMake / Make / Meson / other + actual config paths>
- C targets, compiler/linker and platform ABI: <effective C dialect/flags, libc/SDK, target ABI; reference CMake Profile for common CMake settings>
- Cross compilation: <build/host/target, sysroot/SDK, runner / not applicable>
- Public usage/link requirements: <static/shared, exports, consumers, dependency policy>
- C diagnostic context: <actual C translation units and configuration; reference CMake Profile for CMake database/provider / unavailable>
- Approved C build/check commands: <scope, target and variants; reference CMake Profile for common CMake commands and effects>
- Optimization/hardening policy: <existing flags, measured requirements / none>
- Active C build rule/skill: <c_build.md + c-build / none>

## C Style Profile

Keep only for exact c_style.md + c-style pair. Requires independently active c_core.md + c-core.

- C style enabled: <yes/no>
- Naming/header conventions and style source: <existing project conventions>
- Formatter and config/version: <selected .clang-format/.editorconfig/other / none>
- Authorized format/check scope: <changed paths/ranges, commands and public ABI naming preservation>
- Active C style rule/skill: <c_style.md + c-style / none>

## C++ Core Profile

Keep only for a prepared C++ target. C++17 (no GNU extensions) is the portability reference corresponding to OBS Studio 33.0.1, not a mandatory project downgrade or OBS-specific activation.

- C++ enabled: <yes/no>
- C++ standard and extensions policy: <C++17 / newer verified standard + extensions on/off, per target where different>
- C language standard when C is present: <C17 / actual target C version / none>
- Actual language/compiler version source: <CMake target/preset/CI/toolchain files / project-specific>
- Compiler/stdlib/ABI: <MSVC/Clang/GCC + version + standard library + runtime ABI>
- Target architectures and OS build matrix: <explicit selected targets and configurations>
- Exceptions/RTTI and C/plugin interface policy: <enabled/disabled + library/host contract / none>
- Native plugin/shared-library compatibility: <host SDK/API version + calling convention + export/allocator/lifetime policy / not applicable>
- Selected VS Code C++ diagnostic provider: <cpptools / clangd / other explicitly selected / unavailable>
- Available diagnostics interface and source snapshot: <connected LSP/API + scope / saved-files CLI fallback + limits / unavailable>
- Diagnostic workspace/build context: <selected target/preset + build directory + flags/include defines + compile DB or equivalent provider>
- Analyzer version/severity and acceptance policy: <selected clang-tidy/clangd/compiler/other config and blocking criteria / none>
- C++ terminal debugger (optional): <selected GDB/LLDB/CDB + approved isolated command / none>
- Active C++ base rule/skill: <cpp_core.md + cpp-core / none>

## C++20 Profile

Keep only when explicitly selected. Requires independently active `cpp_core.md + cpp-core`. Even with the `cpp-20` stack entry or exact lists, declare the version and pair here. Existing C++ projects can continue using C++ Core alone. Keep C++17 targets and consumers at their declared standard.

- Supported language contract: <C++20>
- Active C++20 rule/skill: <cpp_20.md + cpp-20>
- C++20 scope: <targets and configurations, per-source exceptions, effective modes and extensions, evidence in build/CI>
- Public requirements: <minimum standard per interface, shared headers/templates, consumer targets and ABI constraints / internal only>
- Feature support: <selected compiler and standard library versions from C++ Core, relevant feature levels and limitations>
- Optional facilities: <existing coroutine runtime, cancellation protocol, module interfaces and build support where applicable / none>
- Validation: <applicable entries in Build And Validation Commands, including supported C++17 consumers if present>

## C++ Style Profile

Keep only when selected; requires the active cpp-core base rule/skill.

- Style configuration: <.clang-format/.editorconfig/project conventions + paths / none>
- Selected clang-format and version: <version + command / none>
- Formatting scope and public/Qt ABI naming preservation: <changed paths/lines + policy>
- Active C++ style rule/skill: <cpp_style.md + cpp-style / none>

## C++ CMake Profile

Keep only for selected C++ CMake projects; requires independently active cpp_core.md + cpp-core and cmake_core.md + cmake-core. Common settings belong in CMake Profile, not here. When updating a previously active cpp-cmake profile, explicitly copy and activate the new CMake pair and move existing common fields to CMake Profile as part of the authorized update; validate full closure before use. Do not silently enable unrelated overlays or assume values.

- C++ CMake enabled: <yes/no>
- C++ targets and effective dialect/features/extensions: <target properties and actual commands>
- C++ runtime/stdlib/ABI and exceptions/RTTI: <actual target and consumer contracts>
- Mixed C/C++ linker and language boundaries: <actual target requirements / none>
- C++ modules and scan/consumer matrix: <supported toolchain/generator/version and commands / none>
- C++ header/library/plugin consumers and Qt integration if selected: <actual contracts / none>
- Active C++ CMake rule/skill: <cpp_cmake.md + cpp-cmake / none>

## C++ Testing Profile

Keep only when selected; requires the active cpp-core base rule/skill.

- Test framework/runner versions: <GoogleTest/Catch2/doctest/custom/CTest + actual versions / none>
- Unit/integration/plugin/E2E boundaries and fixtures: <paths + environment isolation and allowed effects>
- Target tests and required suite command: <project-owned commands + platform/build config>
- Optional sanitizer targets and support matrix: <ASan/UBSan/TSan/LSan + exact commands / disabled>
- Coverage policy: <disabled / selected toolchain metric, source scope, thresholds and commands approved by owner>
- Performance benchmark policy: <none / representative matrix + repeat commands>
- Active C++ testing rule/skill: <cpp_testing.md + cpp-testing / none>


## C++ HTTP Client Profile

Keep only when the project selects the exact `cpp_http_client.md + cpp-http-client` pair. Requires the active C++ Core rule/skill. The profile is for outgoing HTTP, not inbound servers.

- C++ HTTP client enabled: <yes/no>
- Selected client/transport and exact version source: <libcurl / cpr / other project-approved transport + manifest/SDK/CI version>
- Runtime protocol capabilities: <HTTP/1.1 / HTTP/2 + actual client build/TLS/backend and negotiated version verification / project-specific>
- External API origins, auth and trust boundary: <explicit endpoints, methods, credentials source and allowed redirects / none>
- Session, connection pool and callback owner/lifetime: <application/service/plugin owner + shutdown/unload policy>
- Request and response contract: <methods, expected status/JSON/content types, request body replayability, maximum sizes and streaming policy>
- Timeouts/cancellation: <connect, inactivity/read, per-attempt, total operation, cancellation + project-approved values>
- HTTP retry policy: <disabled / exact allowed operations, idempotency, status/errors, attempts, Retry-After, bounded backoff/jitter and total budget>
- Rate/concurrency limits: <none / actual upstream quota + existing project-owned limiter and request/stream budgets>
- SSE enabled and API contract: <no / endpoint, MIME, parser limits, heartbeat, cursor resume, reconnect, dedup/gap policy and terminal conditions>
- Application logging/disclosure policy reference: <existing approved project policy + log destinations/categories / none>
- Isolated HTTP/HTTP2/SSE test commands: <project-owned fixtures and checks / none>
- Active C++ HTTP rule/skill: <cpp_http_client.md + cpp-http-client / none>

## Qt 6 Core Profile

Keep only for a verified Qt 6 target; requires the active cpp-core base rule/skill.

- Qt enabled and SDK exact version: <Qt 6.x.y + selected installed/CI package>
- Qt components and module versions: <Core/Network/other actually used components>
- Qt ABI/deployment compatibility: <library linkage, platform SDK, plugin and runtime policy>
- QObject/metaobject/thread/event-loop contract: <project-specific ownership and lifecycle policy>
- Qt CMake targets, moc/uic/rcc and generated artifact policy: <existing target/configuration>
- Clazy Qt diagnostics: <enabled with selected checks + tool version / unavailable/none>
- Versioned Qt documentation source: <Qt Documentation MCP/Context7/official version-matched docs / none>
- Active Qt core rule/skill: <qt_core.md + qt-core / none>


## Qt HTTP Client Profile

Keep only when the project selects the exact `qt_http_client.md + qt-http-client` pair. Requires active `cpp-http-client` and `qt-core` rule/skill pairs; it does not require Qt Widgets, Qt Quick or Qt Testing by default.

- Qt HTTP enabled: <yes/no>
- Qt Network SDK/module version and target: <existing Qt 6.x.y Network module + CMake target>
- QNetworkAccessManager/QNetworkReply owner and thread/event-loop policy: <real owner + reply cleanup/auto-delete + plugin/service shutdown>
- Optional Qt REST/request factory APIs: <unused / exact supported Qt 6.7+ QRestAccessManager or QNetworkRequestFactory usage>
- HTTP protocol policy: <default negotiated HTTP/2 with HTTP/1.1 fallback / explicit permitted overrides + actual reply verification>
- Request status, TLS/proxy/redirect and auth policy: <reference shared C++ HTTP profile + Qt-specific attributes/settings>
- Transfer inactivity timeout versus total operation deadline: <effective request/manager timeout + actual total budget/cancellation>
- Qt retry scheduling: <disabled / project-approved per-operation QTimer strategy, attempt/backoff limits and cancellation>
- Qt SSE implementation: <disabled / QNetworkReply readyRead parser, bounded buffers, Last-Event-ID, retry delay, terminal HTTP 204, teardown>
- Real Qt Network test environment and commands: <QCoreApplication/Qt Test/loopback server with HTTP2 support where required / none>
- Active Qt HTTP rule/skill: <qt_http_client.md + qt-http-client / none>

## Qt Widgets Profile

Keep only for Qt Widgets projects; requires the active Qt Core pair.

- Qt Widgets enabled: <yes/no>
- UI/form/layout/model/view ownership: <source roots and .ui/autogen policy>
- GUI thread and platform/window event behavior: <existing contract>
- Active Qt Widgets rule/skill: <qt_widgets.md + qt-widgets / none>

## Qt Testing Profile

Keep only for Qt-specific tests; requires the active cpp-testing and qt-core base pairs.

- Qt Test module and runner: <QTest/CTest/QML test runner + actual version and paths>
- Qt application/GUI test environment: <QCoreApplication/QGuiApplication/QApplication + display/offscreen constraints>
- Qt signal/model/widget/QML test scopes: <paths + project commands>
- Async waits, worker shutdown and fixture policy: <actual config>
- Active Qt testing rule/skill: <qt_testing.md + qt-testing / none>

## Qt Quick / QML Profile

Keep only for Qt Quick/QML; requires the active Qt Core pair, not qt-widgets.

- Qt Quick/Controls/QML modules and versions: <versioned selected components/URIs>
- QML source/import/resource paths and CMake registration: <existing target/layout/policy>
- QML/C++ ownership, property notification and type exposure: <project-specific contract>
- QML diagnostic tools and commands: <configured qmlls/qmllint/qmlformat + scope / none>
- QML test/preview/profiler integrations (optional): <authorized runner/MCP + versions/commands / disabled>
- Active Qt Quick/QML rule/skill: <qt_quick_qml.md + qt-quick-qml / none>

## Java and JVM selection

Keep only applicable profiles below. Explicitly activate every required rule and skill, including transitive dependencies, and include `.agents/rules/material_dependencies.md` for dependent materials. A skill alone does not activate its own rule. Use exact enabled pairs and verified versions for version-specific guidance even when using Active Stack Profiles or exact lists. Explicitly scope different JDKs, libraries and packaging modes to their actual modules. Never install the listed technologies by selecting a profile.

- Shared dependency and version authority: <Dependency Policy, approved libraries, platform and override owners / none>
- Shared trust, redaction and data disclosure policy: <Security Profile, approved destinations and allowed fields for diagnostics, logs, traces and exports / none>
- JVM release obligations: <build, minimum consumer, test and deployment versions per artifact, supported combinations and evidence / none>

## Java Core Profile

No prerequisite pair.

- Java Core enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Compiler, build and deployment JDKs: <project contract and evidence / not applicable>
- Minimum consumer release, preview policy and generated sources: <project contract and evidence / not applicable>
- Public API, nullness defaults, errors, resource owners, approved libraries: <project contract and evidence / not applicable>
- Active Java Core rule/skill: <java_core.md + java-core / none>

## Java 25 Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java 25 enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- JDK 25 modules and exact vendor/build: <project contract and evidence / not applicable>
- Output release and consumer JVM per artifact, Java 21 contract and proof: <project contract and evidence / not applicable>
- Preview opt-in by module and phase, native access and migration checks: <project contract and evidence / not applicable>
- Active Java 25 rule/skill: <java_25.md + java-25 / none>

## Java Concurrency Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Concurrency enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Execution model and JDK per path: <project contract and evidence / not applicable>
- Maximum running, waiting and retained bytes per resource, overload response: <project contract and evidence / not applicable>
- Deadlines, context, cancellation, shutdown owner and metrics: <project contract and evidence / not applicable>
- Active Java Concurrency rule/skill: <java_concurrency.md + java-concurrency / none>

## Java Testing Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Testing enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Test engines, platform and launcher versions: <project contract and evidence / not applicable>
- Fixture isolation, seed and clock policy, parallel resources and container permissions: <project contract and evidence / not applicable>
- Focused and required suites, approved stress or benchmark tools: <project contract and evidence / not applicable>
- Active Java Testing rule/skill: <java_testing.md + java-testing / none>

## Java Quality Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Quality enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- JDK, language server, project import and diagnostics provider: <project contract and evidence / not applicable>
- Compiler plugins, nullness scope, inspection profile, quality gates: <project contract and evidence / not applicable>
- EditorConfig hierarchy, generated-code exclusions and coverage inputs: <project contract and evidence / not applicable>
- Active Java Quality rule/skill: <java_quality.md + java-quality / none>

## Java Security Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Security enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Assets, principals, tenants and trust boundaries: <project contract and evidence / not applicable>
- Project security policy, supported ASVS targets and API risks: <project contract and evidence / not applicable>
- Allowed destinations, parsers, quotas, credential sources and redaction rules: <project contract and evidence / not applicable>
- Active Java Security rule/skill: <java_security.md + java-security / none>

## Java Library API Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Library API enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Published artifacts, baseline release and supported consumers: <project contract and evidence / not applicable>
- Public and reflective surface, SPI and JPMS contracts: <project contract and evidence / not applicable>
- Comparison tools, consumer fixtures and compatibility policy: <project contract and evidence / not applicable>
- Active Java Library API rule/skill: <java_library_api.md + java-library-api / none>

## Java Service E2E Testing Profile

Activate `java_testing.md + java-testing` independently. Include all transitive dependencies.

- Java Service E2E Testing enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Service artifact, process owner, entrypoints and readiness: <project contract and evidence / not applicable>
- Permitted real dependencies, test doubles, fixtures and isolated namespace: <project contract and evidence / not applicable>
- Deadlines, observable effects, fault injection, cleanup and evidence: <project contract and evidence / not applicable>
- Active Java Service E2E Testing rule/skill: <java_service_e2e_testing.md + java-service-e2e-testing / none>

## JVM Diagnostics Profile

No prerequisite pair.

- JVM Diagnostics enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- JVM vendor, release, flags, container limits and workload: <project contract and evidence / not applicable>
- Diagnostic access, allowed impact, capture size, retention and redaction: <project contract and evidence / not applicable>
- Baseline, latency, throughput, memory and startup criteria: <project contract and evidence / not applicable>
- Active JVM Diagnostics rule/skill: <jvm_diagnostics.md + jvm-diagnostics / none>

## Gradle Core Profile

No prerequisite pair.

- Gradle Core enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Build roots, Wrapper version and validated distribution and JAR provenance: <project contract and evidence / not applicable>
- Daemon JVM, DSL, settings, included builds, plugins and compatibility evidence: <project contract and evidence / not applicable>
- Repositories, catalog and BOM authority, resolvable configurations and constraints: <project contract and evidence / not applicable>
- Lock mode, covered configurations, lockfiles, verification metadata, authorized updates and cache policy: <project contract and evidence / not applicable>
- Active Gradle Core rule/skill: <gradle_core.md + gradle-core / none>

## Java Gradle Profile

Activate `java_core.md + java-core`, `gradle_core.md + gradle-core` independently. Include all transitive dependencies.

- Java Gradle enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Modules, plugin versions, DSL and source sets: <project contract and evidence / not applicable>
- Compiler toolchain, release, test launchers and consumer attributes: <project contract and evidence / not applicable>
- Processor paths, generated sources, enhancement and packaging order: <project contract and evidence / not applicable>
- Active Java Gradle rule/skill: <java_gradle.md + java-gradle / none>

## Gradle Publishing Profile

Activate `gradle_core.md + gradle-core` independently. Include all transitive dependencies.

- Gradle Publishing enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Publication coordinates, component, classifiers and repository policy: <project contract and evidence / not applicable>
- API dependencies, constraints, version mapping and supported Maven and Gradle consumers: <project contract and evidence / not applicable>
- Reproducibility, signing, SBOM, provenance and release gates: <project contract and evidence / not applicable>
- Active Gradle Publishing rule/skill: <gradle_publishing.md + gradle-publishing / none>

## JVM ProGuard Profile

No prerequisite pair.

- JVM ProGuard enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Explicit transformation goal and stages, ProGuard distribution and integration versions: <project contract and evidence / not applicable>
- Program and library inputs, target JVM, entry points and dynamic access contract: <project contract and evidence / not applicable>
- Packaging owner, compatibility fixtures, mapping identity, retention and ReTrace access: <project contract and evidence / not applicable>
- Active JVM ProGuard rule/skill: <jvm_proguard.md + jvm-proguard / none>

## Spring Framework Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Spring Framework enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Framework version, context hierarchy and bean ownership: <project contract and evidence / not applicable>
- Proxy mode, advisor order, transaction managers and propagation: <project contract and evidence / not applicable>
- Async executor, event delivery guarantees and shutdown: <project contract and evidence / not applicable>
- Active Spring Framework rule/skill: <spring_framework.md + spring-framework / none>

## Spring Boot Profile

Activate `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring Boot enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Boot patch, resolved BOM, Framework, JDK, build and deployment evidence: <project contract and evidence / not applicable>
- Module and starter choices, auto-configuration conditions and property precedence: <project contract and evidence / not applicable>
- Task execution, lifecycle, readiness and graceful shutdown budgets: <project contract and evidence / not applicable>
- Active Spring Boot rule/skill: <spring_boot.md + spring-boot / none>

## Spring Boot Testing Profile

Activate `spring_boot.md + spring-boot`, `java_testing.md + java-testing` independently. Include all transitive dependencies.

- Spring Boot Testing enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Boot test modules, selected slices and full-context boundaries: <project contract and evidence / not applicable>
- Service connections, lifecycle owner, database replacement and committed data cleanup: <project contract and evidence / not applicable>
- Security filters, context caching and test parallelism: <project contract and evidence / not applicable>
- Active Spring Boot Testing rule/skill: <spring_boot_testing.md + spring-boot-testing / none>

## Spring MVC Profile

Activate `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring MVC enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Servlet container, mappings, dispatch types and trusted proxy boundary: <project contract and evidence / not applicable>
- Binding and validation policy, multipart limits and error contract: <project contract and evidence / not applicable>
- Async executor, response lifecycle and timeouts: <project contract and evidence / not applicable>
- Active Spring MVC rule/skill: <spring_mvc.md + spring-mvc / none>

## Spring WebFlux Profile

Activate `spring_framework.md + spring-framework`, `java_concurrency.md + java-concurrency` independently. Include all transitive dependencies.

- Spring WebFlux enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Reactive server, adapter, schedulers and blocking boundaries: <project contract and evidence / not applicable>
- Concurrency, prefetch, payload limits, discard and cancellation policy: <project contract and evidence / not applicable>
- Subscriber context, transaction scope and stream diagnostics: <project contract and evidence / not applicable>
- Active Spring WebFlux rule/skill: <spring_webflux.md + spring-webflux / none>

## Spring Security Profile

Activate `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring Security enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Security version, servlet or reactive execution, routes and chain order: <project contract and evidence / not applicable>
- Identity, issuers, credentials, sessions, CSRF and CORS policy: <project contract and evidence / not applicable>
- Object and tenant grants, method security, management and error routes: <project contract and evidence / not applicable>
- Active Spring Security rule/skill: <spring_security.md + spring-security / none>

## Java REST and OpenAPI Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java REST and OpenAPI enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- API version, HTTP contract and specification source of truth: <project contract and evidence / not applicable>
- OpenAPI dialect, code generation, springdoc and Swagger versions: <project contract and evidence / not applicable>
- Compatibility baseline, docs exposure and consumer test policy: <project contract and evidence / not applicable>
- Active Java REST and OpenAPI rule/skill: <java_rest_openapi.md + java-rest-openapi / none>

## Java HTTP Client Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java HTTP Client enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Selected client, underlying transport, HTTP version and proxy settings: <project contract and evidence / not applicable>
- Pool, pending acquisition, connect, TLS, response and end-to-end budgets: <project contract and evidence / not applicable>
- Body limits, retries, redirects, ownership and cancellation: <project contract and evidence / not applicable>
- Active Java HTTP Client rule/skill: <java_http_client.md + java-http-client / none>

## Java Vert.x Profile

Activate `java_concurrency.md + java-concurrency` independently. Include all transitive dependencies.

- Java Vert.x enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Vert.x version, deployment model and context owners: <project contract and evidence / not applicable>
- Event loop and worker budgets, outstanding requests and stream flow control: <project contract and evidence / not applicable>
- Codec selection, event bus delivery contract and shutdown: <project contract and evidence / not applicable>
- Active Java Vert.x rule/skill: <java_vertx.md + java-vertx / none>

## Java Netty Profile

Activate `java_concurrency.md + java-concurrency` independently. Include all transitive dependencies.

- Java Netty enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Resolved Netty line, native transport and deployment architecture: <project contract and evidence / not applicable>
- Pipeline order, frame and buffer ownership, allocator and leak diagnostics: <project contract and evidence / not applicable>
- Channel writability, offload budgets, event loops and shutdown: <project contract and evidence / not applicable>
- Active Java Netty rule/skill: <java_netty.md + java-netty / none>

## Java Data Contracts Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Data Contracts enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Wire formats, schema versions and historical payloads: <project contract and evidence / not applicable>
- Mapper, codec, annotation processor and validator versions per boundary: <project contract and evidence / not applicable>
- Null, unknown field, time, number, size and validation policy: <project contract and evidence / not applicable>
- Active Java Data Contracts rule/skill: <java_data_contracts.md + java-data-contracts / none>

## Java Configuration Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Configuration enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Config implementation, version, CDI or standalone lifecycle: <project contract and evidence / not applicable>
- Source ordinal, profile order, environment mapping and converter precedence: <project contract and evidence / not applicable>
- Required keys, secret handling, refresh semantics and failure policy: <project contract and evidence / not applicable>
- Active Java Configuration rule/skill: <java_config.md + java-config / none>

## Java SQL Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java SQL enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Engine, edition, JDBC driver, schema, session settings and isolation from Database Profile: <project contract and evidence / not applicable>
- Connection budget per pool and replica, acquisition, statement and transaction timeouts: <project contract and evidence / not applicable>
- Transaction manager, retry classification, migration tooling and deployment order: <project contract and evidence / not applicable>
- Active Java SQL rule/skill: <java_sql.md + java-sql / none>

## Spring JDBC Profile

Activate `java_sql.md + java-sql`, `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring JDBC enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- DataSource, manager, templates and dialect: <project contract and evidence / not applicable>
- Bind types, result cardinality, pagination and generated keys: <project contract and evidence / not applicable>
- Batch sizes, fetch settings, streaming owner and timeout policy: <project contract and evidence / not applicable>
- Active Spring JDBC rule/skill: <spring_jdbc.md + spring-jdbc / none>

## Spring Data JPA Profile

Activate `java_sql.md + java-sql`, `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring Data JPA enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- JPA provider, persistence unit, transaction manager and schema ownership: <project contract and evidence / not applicable>
- Aggregate identity, associations, fetch plans, projections and session lifetime: <project contract and evidence / not applicable>
- Concurrency, version policy, bulk operations and SQL regression criteria: <project contract and evidence / not applicable>
- Active Spring Data JPA rule/skill: <spring_data_jpa.md + spring-data-jpa / none>

## Java Ebean Profile

Activate `java_sql.md + java-sql` independently. Include all transitive dependencies.

- Java Ebean enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Ebean version, database instance, query generator and enhancement integration: <project contract and evidence / not applicable>
- Entity packages, generated source roots, test and release classpath: <project contract and evidence / not applicable>
- Transaction binding, fetch paths, cache invalidation and SQL checks: <project contract and evidence / not applicable>
- Active Java Ebean rule/skill: <java_ebean.md + java-ebean / none>

## Java Redis Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Redis enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Redis server, topology, client version and connection ownership: <project contract and evidence / not applicable>
- Namespace, slot placement, codec, expiry and consistency requirements: <project contract and evidence / not applicable>
- Pool limits, deadlines, reconnect, failure and retry policy: <project contract and evidence / not applicable>
- Active Java Redis rule/skill: <java_redis.md + java-redis / none>

## Java Cache Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Cache enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Cache provider and manager selection, regions and key schema: <project contract and evidence / not applicable>
- Maximum weight or size, TTL, refresh, negative caching and stale limits: <project contract and evidence / not applicable>
- Invalidation after commit, cross-node guarantees and outage behavior: <project contract and evidence / not applicable>
- Active Java Cache rule/skill: <java_cache.md + java-cache / none>

## Java Messaging Profile

Activate `java_concurrency.md + java-concurrency` independently. Include all transitive dependencies.

- Java Messaging enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Delivery semantics, failure windows, ordering keys and retention: <project contract and evidence / not applicable>
- Durable effect, deduplication scope, replay window and acknowledgement owner: <project contract and evidence / not applicable>
- Admission, retry budget, poison message handling and authorized replay: <project contract and evidence / not applicable>
- Active Java Messaging rule/skill: <java_messaging.md + java-messaging / none>

## Java Kafka Profile

Activate `java_messaging.md + java-messaging` independently. Include all transitive dependencies.

- Java Kafka enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Broker and client versions, group protocol, partitioning and isolation: <project contract and evidence / not applicable>
- Producer durability, idempotence, transaction scope and delivery timeout: <project contract and evidence / not applicable>
- Poll owner, assignment, pause and resume, completion tracking and commits: <project contract and evidence / not applicable>
- Active Java Kafka rule/skill: <java_kafka.md + java-kafka / none>

## Spring Kafka Profile

Activate `java_kafka.md + java-kafka`, `spring_framework.md + spring-framework` independently. Include all transitive dependencies.

- Spring Kafka enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Spring Kafka, Kafka client and broker versions, listener container factory: <project contract and evidence / not applicable>
- Record or batch listener, AckMode, async results and transaction manager: <project contract and evidence / not applicable>
- Error handler, rollback processor, retry topology, DLT and recovery criteria: <project contract and evidence / not applicable>
- Active Spring Kafka rule/skill: <spring_kafka.md + spring-kafka / none>

## Java NATS and JetStream Profile

Activate `java_messaging.md + java-messaging` independently. Include all transitive dependencies.

- Java NATS and JetStream enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- jnats and server versions, Core or JetStream, account and subjects: <project contract and evidence / not applicable>
- Stream retention, consumer identity, filters, replay and ack policy: <project contract and evidence / not applicable>
- Pull limits, AckWait, BackOff, MaxDeliver, advisories and shutdown: <project contract and evidence / not applicable>
- Active Java NATS and JetStream rule/skill: <java_nats_jetstream.md + java-nats-jetstream / none>

## Java Resilience Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Resilience enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Protected operations, total deadlines and failure classification: <project contract and evidence / not applicable>
- Library and mode, interceptors, retry ownership and attempt limits: <project contract and evidence / not applicable>
- Bulkhead scope, breaker thresholds, probes, fallback and metrics: <project contract and evidence / not applicable>
- Active Java Resilience rule/skill: <java_resilience.md + java-resilience / none>

## Java Observability Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java Observability enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- SLF4J provider, log routing, encoding, redaction and retention policy: <project contract and evidence / not applicable>
- Meters, tag budget, histograms, traces, sampling and propagation: <project contract and evidence / not applicable>
- Actuator paths, access, probes, Prometheus scrape and alert expectations: <project contract and evidence / not applicable>
- Active Java Observability rule/skill: <java_observability.md + java-observability / none>

## Java S3 Profile

Activate `java_core.md + java-core` independently. Include all transitive dependencies.

- Java S3 enabled: <yes/no>
- Scope and exact versions: <modules or tasks, versions and evidence>
- Provider, endpoint, region, addressing, SDK BOM, transport and credential sources: <project contract and evidence / not applicable>
- Object ownership, conditional writes, retention, checksums and encryption policy: <project contract and evidence / not applicable>
- Transfer size, concurrency, retryability, deadlines and multipart cleanup: <project contract and evidence / not applicable>
- Active Java S3 rule/skill: <java_s3.md + java-s3 / none>

## Kotlin Core Profile

Keep only for a verified Kotlin target. Select the exact kotlin_core.md + kotlin-core pair for this base profile; no coroutine, Flow, Android or other framework is implied. When only the core skill is independently selected, its optional rule is not automatically active.

- Kotlin enabled: <yes/no>
- Actual compiler and source of truth: <version + build/CI/manifest paths>
- Language and API levels, stdlib: <effective languageVersion/apiVersion/stdlib by compilation>
- Target/platform/source sets: <JVM/Android/Native/JS/Wasm/KMP + modules/targets/variants and shared/platform boundaries>
- Build system and plugin: <Gradle Wrapper + Kotlin plugin or built-in Kotlin / Maven / other + verified versions>
- Effective compilation options and plugins: <extension/target/task configuration + opt-ins + compiler plugins>
- JVM/Android when applicable: <build JDK + toolchain JDK + runtime JDK/API + Kotlin jvmTarget + Java target/release; AGP/minSdk/desugaring if Android / not applicable>
- Existing style/format configuration: <.editorconfig and configured tools + versions / none>
- Public API compatibility policy: <source/binary/behavioral/interop scope + baseline / internal-only or project-specific>
- Resource ownership and lifecycle policy: <owned/borrowed boundaries, shutdown and verification / project-specific>
- Selected Kotlin diagnostics: <Kotlin LSP/IDE inspections/compiler/other + version and target/build context / unavailable>
- Available diagnostics interface: <verified LSP/API and saved snapshot scope / approved CLI fallback and limits / unavailable>
- Diagnostic acceptance policy: <severity/config/baseline + introduced/existing findings + required versus optional checks>
- Active Kotlin core rule/skill: <kotlin_core.md + kotlin-core / none>

## Kotlin Coroutines Profile

Keep only when the project selects the exact kotlin_coroutines.md + kotlin-coroutines pair and uses compatible kotlinx.coroutines. Requires independently active kotlin_core.md + kotlin-core and material_dependencies.md. Runtime/library presence is not material activation.

- Kotlin coroutines enabled: <yes/no>
- kotlinx.coroutines resolved modules and versions: <core and other selected modules + source sets/targets>
- Coroutine scope/Job ownership: <operation/component/application owners and borrowed scopes + lifecycle/restart>
- Dispatcher and blocking API policy: <supported dispatchers + actual I/O/thread affinity and injection boundary>
- Concurrency and synchronization: <in-flight/queue bounds, state owners and primitive choices / project-specific>
- Failure/cancellation/timeout policy: <propagation/supervision, operation-owned timeouts, required cleanup and join>
- Callback/channel resource ownership: <registration, transfer, capacity/overflow and shutdown where relevant / none>
- Coroutine diagnostics (optional): <supported selected tools and version + authorized commands / none>
- Active Kotlin coroutines rule/skill: <kotlin_coroutines.md + kotlin-coroutines / none>

## Kotlin Flow Profile

Keep only for the exact kotlin_flow.md + kotlin-flow pair. Requires independently active kotlin_coroutines.md + kotlin-coroutines and its transitive core pair, validated through material_dependencies.md. Does not select Android lifecycle or Compose.

- Kotlin Flow enabled: <yes/no>
- State and event contracts: <authoritative owners, immutable snapshots, initial/equality/transition semantics>
- Delivery/order/loss semantics: <cold/hot, expected subscribers, replay/buffer/overflow, processing acknowledgment if required>
- Sharing and collection lifecycle: <scope owner + selected start/stop/replay expiration and upstream restart policy>
- Flow failure and cancellation: <operator/context/error/completion contracts + callback release>
- Active Kotlin Flow rule/skill: <kotlin_flow.md + kotlin-flow / none>

## Kotlin Testing Profile

Keep only for the exact kotlin_testing.md + kotlin-testing pair. Requires independently active kotlin_core.md + kotlin-core. Synchronous tests do not require coroutine or Flow materials. For coroutine and Flow-specific guidance explicitly select the corresponding rule/skill pairs and their complete hard dependency closure; do not activate them from test-library presence.

- Kotlin testing enabled: <yes/no>
- Test framework/runner and versions: <kotlin.test adapter/JUnit/other selected runner + target/source sets/variants>
- Selected async test tools (if active): <compatible kotlinx-coroutines-test/other and optional Flow test library + versions / none>
- Test scheduling policy: <shared virtual scheduler and injected dispatchers + Main reset/isolation if applicable / none>
- Unit/integration/concurrent/platform boundaries and fixtures: <test paths, environments and resource owners>
- Focused and required suite commands: <project commands + target/build configuration>
- Real concurrency checks (when relevant): <representative runtime, bounded stress/interleaving checks / none>
- Coverage and benchmark policy: <selected tool/metric/source scope/threshold/commands / disabled>
- Active Kotlin testing rule/skill: <kotlin_testing.md + kotlin-testing / none>

## Android Core Profile

Keep only for a verified Kotlin Android application/library using the exact android_core.md + android-core pair. Requires independently active kotlin_core.md + kotlin-core. Select coroutine and Flow pairs separately when their guidance is needed; no Hilt, Room, DataStore, Compose or WorkManager dependency is implied.

- Android core enabled: <yes/no>
- Modules, app IDs, namespaces, process/component and source-set boundaries: <actual paths and roles>
- SDK and supported device/API behavior: <compileSdk, minSdk, targetSdk, extension/features, supported combinations and source of truth>
- Lifecycle, UI/data/domain ownership and state restoration: <component/ViewModel scope, authoritative state, persistent vs saved state, process-death contract>
- Selected AndroidX/framework and DI/storage versions: <actual libraries, Hilt/Room/DataStore/WorkManager or alternatives / none>
- Background work/service policy: <owner, foreground type/permissions, job constraints, shutdown>
- Persistence and migration policy: <stores, schemas, versions, migration/backup and gates / none>
- Permissions, exported components, intents, network and callback owners: <actual contract; security policy in Android Security Profile if selected>
- Active Android core rule/skill: <android_core.md + android-core / none>

## Android Gradle Profile

Keep only for Android Gradle builds with the exact `android_gradle.md + android-gradle` pair. Also copy and independently activate `gradle_core.md + gradle-core` and include the dependency validator. Use the Gradle Core Profile for shared configuration and the AGP matrix here for Android. No Kotlin source, native language or Android application framework is implied.

- Android Gradle enabled: <yes/no>
- Wrapper, distribution checksum and AGP: <actual versions/paths and compatibility matrix>
- JDK/Gradle daemon and compilation toolchains: <versions, source/target/jvmTarget, desugaring>
- Kotlin integration and processors: <built-in/external/none by module, resolved KGP, compiler plugins, KSP/kapt versions / none>
- SDK and native build settings: <actual SDK/build tools and module SDK levels; NDK/CMake/ABI or reference Android NDK JNI Profile / none>
- Variant-specific dependency resolution: <configurations, attributes, overrides and exclusions under the shared Gradle policy>
- Modules, build types, flavors, source sets and required variants: <actual graph and artifact matrix>
- Manifest/resource merge and generated sources: <paths and validation>
- Packaging, signing, R8 and distribution: <APK/AAB/splits, expected signer, artifact/mapping/symbol handling, no secret values>
- CI/cache/tooling and lint/diagnostics: <authorized commands, versioned environment, baseline and required gates>
- Active Android Gradle rule/skill: <android_gradle.md + android-gradle / none>

## Android Compose Profile

Keep only for the exact android_compose.md + android-compose pair. Requires independently active android_core.md + android-core and its transitive Kotlin core pair. Select coroutine/Flow materials independently where used; no navigation/design dependency is implied.

- Android Compose enabled: <yes/no>
- Compose runtime/UI/compiler plugin, BOM and Material versions: <resolved versions and modules>
- State, actions, ViewModel/screen owner and composition effects: <ownership, collection, restoration and cancellation>
- Navigation and deep links: <actual implementation/version, argument and back-stack contracts / none>
- Design system, window/insets/adaptive policy: <existing tokens, supported sizes/postures, font scale, RTL/theme>
- Accessibility/semantics and visual acceptance: <required behaviors, devices, approved references>
- UI performance and previews: <selected tools, release-like benchmark workload/commands / none>
- Active Android Compose rule/skill: <android_compose.md + android-compose / none>

## Android UI/UX Profile

Keep only for the exact android_ui_ux.md + android-ui-ux pair. Requires independently selected apple-hig-design in Active Skills and dependency validation. No apple_design.md, Android Compose/core/testing, browser tools, new library or Material migration is implied. Design-only tasks need no runtime session; use approved requirements and distinguish unverified implementation.

- Android UI/UX enabled: <yes/no>
- Product/design contract and language: <approved paths / project-specific>
- Actual UI toolkit, Material/design-system versions and token/component ownership: <project-specific / design-only / none>
- Target surfaces, window widths/heights, form factors and input modes: <declared scope>
- Theme, locale/RTL, text/display scale and motion policy: <project-specific>
- Accessibility baseline and assistive technology checks: <applicable requirements, device/settings, commands / project-specific>
- User journeys, navigation, states and recovery acceptance: <approved references>
- Apple HIG adaptation policy: <transferable principles only, Android constraints, approved deviations>
- Visual/usability/runtime evidence: <variant, device/API/window matrix, authorized tools, artifact/redaction policy / design-only>
- Active Android UI/UX rule/skill: <android_ui_ux.md + android-ui-ux / none>

## Android Testing Profile

Keep only for the exact android_testing.md + android-testing pair. Requires independently active android_core.md + android-core and kotlin_testing.md + kotlin-testing, including their transitive Kotlin core pair. No Compose, native engine, emulator or particular test framework is implied.

- Android testing enabled: <yes/no>
- Source sets, runners/frameworks and versions: <JVM/AndroidX Test/Compose/Espresso/UI Automator/other as selected>
- Required test boundaries and independent oracles: <unit, simulated, instrumentation, UI/system, hardware, native, performance as applicable>
- Device and artifact matrix: <API, target behavior, ABI, page size, variant, window/hardware and required coverage>
- ADB/emulator/physical device authorization and ownership: <serial/AVD, allowed operations, fixtures, isolated data and cleanup>
- Logs/diagnostics and evidence policy: <targeted Logcat, test count, artifacts/hashes, reports, redaction>
- Lifecycle, permission, failure and restoration scenarios: <requirements and approved commands>
- Performance and coverage: <selected metric/threshold/runner and representative workload / none>
- Active Android testing rule/skill: <android_testing.md + android-testing / none>

## Android NDK JNI Profile

Keep only for the exact android_ndk_jni.md + android-ndk-jni pair. The skill has no required material dependencies; its rule requires that skill. Independently select actual C/C++/Go/CMake/Kotlin materials for their domains. No particular native language, build system, or VPN is implied.

- Android NDK JNI enabled: <yes/no>
- Native boundary and actual implementations: <managed declarations, generated headers, JNI registration, native libraries and consumers>
- NDK, Clang/linker, C/C++ runtime and native API: <versions, compiler target/flags, supported minSdk>
- ABI and page-size matrix: <actual architectures, 4/16 KB support and delivery requirements>
- Build/packaging pipeline: <AGP externalNativeBuild/CMake/ndk-build/external artifacts, per-ABI paths, prebuilt/transitive SO provenance>
- ABI, ELF and loader contracts: <type/struct mapping, exports, dependencies, R8 keep names/signatures, symbols>
- Reference/thread/callback and memory ownership: <JNI local/global/weak refs, attach/detach, allocator, synchronization and drain>
- FD and runtime lifecycle: <borrow/dup/transfer/close, startup failure, stop/drain, library/runtime residence; Go CGO Profile if selected>
- Validation: <ELF/ZIP/bundle split checks, actual runtime API/ABI/page-size, CheckJNI/sanitizers/symbolication and required commands>
- Active Android NDK JNI rule/skill: <android_ndk_jni.md + android-ndk-jni / none>

## Android VPN Profile

Keep only for the exact android_vpn.md + android-vpn pair. Requires independently active android_core.md + android-core, android_security.md + android-security and network_core.md + network-core, including transitive Kotlin core. When updating an existing Android VPN profile, explicitly copy and activate the new network-core pair; ensure the dependency validator is present and applied by the bootstrap before applying the updated material. No specific protocol, native engine, dynamic routing, pre-connect mechanism or UI is implied.

- Android VPN enabled: <yes/no>
- Backend and versions: <VpnService engine / VpnManager profile / selected supported implementation, capability/API/feature matrix>
- Consent, permissions, service and notification: <prepare/provision, revoke, FGS type and restrictions, user control>
- Desired/observed session state and ownership: <generation, readiness, stop/drain, retry, profile-switch contract>
- TUN/FD and native engine boundary (if applicable): <transfer/close, blocking/wakeup, resource owner / not applicable>
- Upstream socket protection and network selection: <protect/bind/DNS, callbacks and handover>
- Traffic policy: <IPv4/IPv6, routes/include/exclude, per-app, DNS, MTU, bypass, fail-open/fail-closed and replacement semantics>
- Profile/endpoint/credentials: <storage references without secret values, authentication and preconditions / none>
- Background and recovery: <always-on/lockdown, Doze, process death, retry/cancellation, battery policy>
- Device/data-path validation and distribution: <authorized scenarios, test endpoints, leak/FD checks, applicable channel policy / none>
- Active Android VPN rule/skill: <android_vpn.md + android-vpn / none>

## Android Security Profile

Keep only for the exact android_security.md + android-security pair. Requires independently active android_core.md + android-core and its transitive Kotlin core pair. No particular crypto, storage, transport or testing library is implied.

- Android security enabled: <yes/no>
- Threat model, assets and trust boundaries: <actual requirements, data classes, actor capabilities, residual risk>
- Key/secret storage and recovery: <Keystore alias lifecycle, security level/auth requirements, encrypted record format, rotation/invalidation; no secret values>
- Permissions, IPC, URI and external inputs: <effective export/access/caller validation, pending intents, deep links, import/export>
- TLS and network security: <actual platform/custom/native stacks, trust/hostname policy, NSC, pinning/rotation if selected>
- Backup, restore and device transfer: <rules, excluded data, recovery, OEM/API scope>
- Sensitive data logging/diagnostics: <redaction, retention, access and allowed evidence>
- Release/supply chain and security gates: <signing, variant, dependencies, selected MASVS/MASTG controls and commands>
- Active Android security rule/skill: <android_security.md + android-security / none>

## Network Core Profile

Keep only for the exact network_core.md + network-core pair. Language/platform neutral; no hard dependencies for the skill and no specific implementation is implied. Other network profiles reference this shared contract.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- Network Core enabled: <yes/no>
- Architecture and target: <host/router/relay, kernel/userspace/hybrid, actual OS/API versions>
- Address families and transport: <IPv4/IPv6, TCP/UDP/ICMP, unsupported behavior>
- Socket and interface contracts: <bind/source, TUN/TAP format, owner, I/O/wakeup / not applicable>
- Routing and NAT: <authority, policy/table/next-hop, reverse path, mappings / not applicable>
- MTU and packet semantics: <link/tunnel MTU, overhead, PMTUD, fragmentation, offload / not applicable>
- Security/failure/resource policy: <allowed traffic, fallback, bounds, ownership>
- Evidence and validation: <authorized commands, topology/targets, relevant traffic and failure cases>
- Active Network Core rule/skill: <network_core.md + network-core / none>

## Network Data Plane Profile

Keep only for the exact network_dataplane.md + network-dataplane pair. Requires independently active network-core skill only; network_core.md remains optional unless another selected material requires it. BGP/VPN/TUN, stateful flows and fast path are not required.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- Network Data Plane enabled: <yes/no>
- Forwarding model and packet I/O: <kernel/userspace/hybrid/relay; interfaces/endpoints, formats, owners and buffer contracts>
- Packet Flow contract: <existing architecture path/sections or authorized separate document; forward/reverse/local/inner/outer paths and stage table>
- Routing sources and policy: <RIB/FIB, LPM, overrides/exclusions, bootstrap, next-hop, default/unsupported action>
- Consistency and updates: <publication/generation, reader lifetime, enforcement point, stale/update failure behavior>
- Flow lifecycle (if stateful): <identity, pinning/revalidation/termination, timers, queue and egress synchronization / not applicable>
- Protection and local/control paths: <allowed outputs, failure policy, session/security gates, loop/leak prevention>
- Protocol and family scope: <supported/unsupported IP families and transports>
- MTU and resource policy: <MTU/PMTUD, budgets, backpressure, teardown, packet and flow ownership>
- Fast path (if used): <cache eligibility/invalidation, reference equivalence / not applicable>
- Observability and validation: <allowed counters/traces/captures, redaction, approved scenarios/commands, performance baseline>
- Active Network Data Plane rule/skill: <network_dataplane.md + network-dataplane / none>

## IPsec strongSwan Profile

Keep only for the exact ipsec_strongswan.md + ipsec-strongswan pair. Requires independently active network_core.md + network-core; validate complete transitive closure. Also requires independently active c_core.md + c-core. No L2TP, daemon, Go or platform implied.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- IPsec strongSwan enabled: <yes/no>
- Release/backend/build: <strongSwan exact version, kernel XFRM/userspace, libcharon/libipsec, selected plugins/ABI; verified protocol/mode/ESN/IPComp/encapsulation and peer interoperability, unsupported required capability = blocked>
- IKE/ESP and peer policy: <IKEv2 or explicitly approved legacy IKEv1, modes, selectors, authentication/identity, proposal/PFS policy>
- SA lifecycle: <install/rekey/reauth, overlap, DPD/MOBIKE/NAT-T and lifetime as applicable>
- Outer socket and routing: <endpoint reachability, actual ports/bind, selectors and protection>
- Embedding/resource ownership: <init/jobs/listeners, buffers, failure/teardown, license compliance>
- Interoperability and evidence: <authorized peer/versions, SA and real packet tests>
- Active IPsec strongSwan rule/skill: <ipsec_strongswan.md + ipsec-strongswan / none>

## lwIP Expert Profile

Keep only for the exact lwip_expert.md + lwip-expert pair. Requires independently active network_core.md + network-core; validate complete transitive closure. Also requires independently active c_core.md + c-core. No PPP, L2TP or IPsec implied.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- lwIP Expert enabled: <yes/no>
- Version/port/config: <lwIP tag/fork, lwipopts.h, sys_arch, NO_SYS/core-locking, enabled APIs>
- Execution context: <main loop/core thread, callback and lock rules, timers>
- Packet/PCB/netif: <pbuf refs, pools, input/output ownership, lifecycle, MTU>
- PPP/L2TP if selected: <roles/features, authentication, NCP, peer and IPsec boundary / not applicable>
- Resources and validation: <bounded memory, authorized runtime/interop, shutdown and allocation-failure tests>
- Active lwIP Expert rule/skill: <lwip_expert.md + lwip-expert / none>

## WireGuard Go Profile

Keep only for the exact wireguard_go.md + wireguard-go pair. Requires independently active network_core.md + network-core; validate complete transitive closure. Also requires independently active go_core.md + go-core. No specific TUN or OS implied.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- WireGuard Go enabled: <yes/no>
- Version and adapters: <module revision, Go target, tun.Device, conn.Bind, platform capabilities>
- Peer/config policy: <identities and safe key references, endpoints, AllowedIPs, routing authority>
- Session/transport: <device/peer readiness, underlying network protection/bind, roaming, keepalive, MTU>
- Ownership and update policy: <buffer/FD/device/peer lifecycle, config/route consistency, fail behavior>
- Interoperability and evidence: <authorized peer, allowed/denied packet paths, handover/teardown>
- Active WireGuard Go rule/skill: <wireguard_go.md + wireguard-go / none>

## Network BGP Profile

Keep only for the exact network_bgp.md + network-bgp pair. Requires independently active network_core.md + network-core; validate complete transitive closure. GoBGP/BART are optional; coordinate with independently active go-core for actual Go work.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- Network BGP enabled: <yes/no>
- Implementation and topology: <version, peer roles/ASN, families/capabilities, bootstrap path>
- Policy: <import/export, default route, path selection, next hop, optional RPKI/limits/aggregation>
- Control state: <RIB/FIB source reconciliation, update/withdraw, initial snapshot/events, stale and peer loss>
- Prefix lookup implementation: <OS/table/BART or other, versions and concurrency / not applicable>
- Route installation and validation: <effective route authority, authorized peer tests and egress>
- Active Network BGP rule/skill: <network_bgp.md + network-bgp / none>

## gVisor Netstack Profile

Keep only for the exact gvisor_netstack.md + gvisor-netstack pair. Requires independently active network_core.md + network-core; validate complete transitive closure. Also requires independently active go_core.md + go-core. No runsc, VPN or specific endpoint implied.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- gVisor Netstack enabled: <yes/no>
- Revision/platform: <gVisor module revision, Go version, standalone stack and capabilities>
- Stack/link/transport: <protocols, NIC/addresses, endpoint format, routing/forwarding/relay>
- Packet and endpoint ownership: <PacketBuffer, injection/write, request completion, waiter/gonet, shutdown>
- Protection and unsupported policy: <actual egress, spoofing/promiscuity only if approved, failure behavior>
- Validation: <synthetic/authorized actual I/O, MTU, flows, cleanup>
- Active gVisor Netstack rule/skill: <gvisor_netstack.md + gvisor-netstack / none>

## Network DNS Profile

Keep only for the exact network_dns.md + network-dns pair. Requires independently active network_core.md + network-core; validate complete transitive closure. miekg/dns is optional; coordinate with independently active go-core for actual Go work.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- Network DNS enabled: <yes/no>
- Resolver role/version: <stub/forwarder/recursive/authoritative, selected library and versions>
- Upstreams and transport: <UDP/TCP/DoT/DoH/DoQ, trust identity, routing, bootstrap>
- Resolution policy: <split views, address families, timeout/retry/fallback, DNSSEC responsibility>
- Cache and failure semantics: <keys/view scope, TTL, negative and failure caching, invalidation>
- Resource/disclosure/validation: <bounds, allowed diagnostics, authorized response and actual egress tests>
- Active Network DNS rule/skill: <network_dns.md + network-dns / none>

## Network Testing Profile

Keep only for the exact network_testing.md + network-testing pair. Requires independently active network_core.md + network-core; validate complete transitive closure. No specific OS/tool, privilege, VPN or live network access implied.
Select independently; use references to canonical project decisions rather than duplicating or contradicting other active profiles. Replace placeholders with actual evidence; omit unused fields or mark not applicable, and report unknown required policy as unresolved rather than none. No implicit tool installation, live network changes or other profile activation.

- Network Testing enabled: <yes/no>
- Authorized environment: <isolated topology, endpoints, OS/tools/versions, privileges and scope>
- Test matrix and oracles: <protocol/family, routing, failure, resource and interoperability scenarios>
- Impairments and captures: <approved lab interfaces, netem or equivalent, capture/filter/retention/disclosure>
- Performance methodology: <tool/traffic, direction, sizes, rate/duration, baseline and budget / not applicable>
- Resource ownership and cleanup: <unique run IDs, stop/wake/drain, owned processes/handles/namespaces and verification>
- Approved commands and evidence: <actual test/build commands, snapshot and expected/observed data paths>
- Active Network Testing rule/skill: <network_testing.md + network-testing / none>

## C# Profile

Keep only when C# is active.

- C# enabled: `<yes/no>`
- Effective C# language version source: `<Unity Editor / project file / build configuration / project-specific / none>`
- Effective C# language version: `<version / project-specific / none>`
- Runtime/API surface: `<.NET / Unity API Compatibility Level / project-specific / none>`
- Nullable context source: `<.editorconfig / project file / project-specific / disabled / none>`
- Unsafe code policy: `<allowed / forbidden / assembly-specific / project-specific / none>`
- Active C# base rule/skill: `<csharp_core.md + csharp-core / none>`

## C# Style Profile

Keep only when C# style policy is active.

- C# style enabled: `<yes/no>`
- EditorConfig source: `<path(s) / none>`
- Naming policy source: `<.editorconfig / AGENT_PROJECT.md / established source style / none>`
- Formatting policy source: `<.editorconfig / IDE/tooling / project-specific / none>`
- Style diagnostic severity policy: `<project-specific / suggestions by default / none>`
- Formatter scope policy: `<changed files only / targeted globs / full repository / project-specific>`
- Serialized/reflection/framework rename policy: `<preserve contracts / project-specific / none>`
- Active C# style rule/skill: `<csharp_style.md + csharp-style / none>`

## Unity 6.3 Profile

Keep only when Unity is active. The portable profile is version-bounded to Unity 6000.3.x; verify another major/minor line separately.

- Unity enabled: `<yes/no>`
- Unity Editor version source: `<ProjectSettings/ProjectVersion.txt / project-specific / none>`
- Unity Editor version: `<6000.3.x / exact version / none>`
- Priority verified baseline: `<6000.3.24f1 / project-specific / none>`
- Package manifest/lock sources: `<Packages/manifest.json + Packages/packages-lock.json / project-specific / none>`
- Target platforms: `<list / project-specific / none>`
- Scripting backend by target: `<Mono / IL2CPP / project-specific / none>`
- API Compatibility Level: `<value / project-specific / none>`
- Assembly Definition policy: `<runtime/editor/test/feature boundaries / project-specific / none>`
- Enter Play Mode domain reload policy: `<enabled / disabled / project-specific / none>`
- Enter Play Mode scene reload policy: `<enabled / disabled / project-specific / none>`
- Serialization/migration policy: `<project-specific / none>`
- Async policy: `<Awaitable / Task / coroutine / Jobs / project-specific / none>`
- Active Unity core rule/skill: `<unity_core.md + unity-core / none>`

## Unity Editor Profile

Keep only when Unity Editor tooling is active.

- Unity Editor tooling enabled: `<yes/no>`
- Editor assembly/folder policy: `<.asmdef / Editor folders / project-specific / none>`
- Inspector/property UI policy: `<SerializedObject/SerializedProperty / project-specific / none>`
- Undo/prefab/asset persistence policy: `<project-specific / none>`
- Editor UI stack: `<UI Toolkit / IMGUI / mixed / project-specific / none>`
- Active Unity Editor rule/skill: `<unity_editor.md + unity-editor / none>`

## Unity Testing Profile

Keep only when Unity tests are active.

- Unity testing enabled: `<yes/no>`
- Unity Test Framework package/version source: `<Packages/packages-lock.json / project-specific / none>`
- EditMode test assemblies/paths: `<paths / project-specific / none>`
- PlayMode test assemblies/paths: `<paths / project-specific / none>`
- Test isolation policy: `<temporary scenes/assets/state cleanup / project-specific / none>`
- Coverage policy: `<enabled + source/config / disabled / project-specific / none>`
- Active Unity testing rule/skill: `<unity_testing.md + unity-testing / none>`

## Official Unity CLI Profile

Keep only when the official Unity CLI is active. This profile does not apply to unrelated third-party tools named unity-cli.

- Unity CLI enabled: `<yes/no>`
- CLI implementation: `<official Unity CLI / none>`
- CLI executable: `<unity / project-specific / none>`
- CLI version source: `<unity version --format json / project-specific / none>`
- CLI version: `<1.0.0-beta.10 / exact installed version / none>`
- CLI version policy: `<exact/pinned / project-specific>`
- CLI command discovery: `<unity commands --format json / project-specific / none>`
- Vendor skill discovery: `<unity skill show --format json / disabled / none>`
- Live Editor status discovery: `<unity status --format json / project-specific / none>`
- Editor/Pipeline command discovery: `<unity list --format json / project-specific / none>`
- Interactive Editor execution: `<official Unity MCP preferred / unity command / project-specific / none>`
- MCP client/scope: `<Codex project-local / Kimi Code project-local / Kilo Code project-local / global / preconfigured / none>`
- Open-Editor test execution: `<discovered run_tests + test_status via MCP/Pipeline / project-specific / none>`
- Batch/CI test execution: `<unity test / project-specific / none>`
- Project CLI configuration: `<ProjectSettings/UnityCliConfig.json / none>`
- CLI context policy: `<read-only unless explicitly authorized / project-specific>`
- Eval policy: `<fallback-only / forbidden / project-specific>`
- Self-update/install/module/plugin/MCP mutation policy: `<explicit local-environment authorization only / project-specific>`
- Active Unity CLI rule/skill: `<unity_cli.md + unity-cli / none>`

## Game and simulation selection

Keep only applicable profiles. These pairs are independent of engine choice. Select engine, DCC, test and integration materials separately for their own operations. The game profiles do not require one another. Each simulation specialization below uses the Simulation Core pair. No selection enables delegation, data collection, output generation or tool installation.

## Game Design Profile

Keep only when `game-design` is active.

- Active rule/skill: `game_design.md + game-design`
- Player goal, intended audience and experience: `<project evidence, scope or unknown>`
- Core decisions, constraints, state transitions and recovery: `<project evidence, scope or unknown>`
- Progression, difficulty curve and evidence of learning: `<project evidence, scope or unknown>`

## Game Economy Profile

Keep only when `game-economy` is active.

- Active rule/skill: `game_economy.md + game-economy`
- Resource units, ownership, stores, capacities and clocks: `<project evidence, scope or unknown>`
- Production rules, exchanges, prices, rounding and sinks: `<project evidence, scope or unknown>`
- Target scenarios, progression costs and balance limits: `<project evidence, scope or unknown>`

## Game Level Design Profile

Keep only when `game-level-design` is active.

- Active rule/skill: `game_level_design.md + game-level-design`
- Movement modes, camera, scale and collision envelopes: `<project evidence, scope or unknown>`
- Objectives, routes, landmarks, boundaries and recovery: `<project evidence, scope or unknown>`
- Traversal scenarios, streaming constraints and measurements: `<project evidence, scope or unknown>`

## Game Playtesting Profile

Keep only when `game-playtesting` is active.

- Active rule/skill: `game_playtesting.md + game-playtesting`
- Study question, participant criteria and comparison conditions: `<project evidence, scope or unknown>`
- Build, starting state, tasks, assistance and stop conditions: `<project evidence, scope or unknown>`
- Approved collection, consent, retention and reporting limits: `<project evidence, scope or unknown>`

## Game Accessibility Profile

Keep only when `game-accessibility` is active.

- Active rule/skill: `game_accessibility.md + game-accessibility`
- Supported inputs, remapping, alternative actions and assist settings: `<project evidence, scope or unknown>`
- Critical information, equivalent cues, localization and text sizing: `<project evidence, scope or unknown>`
- Target guidance, test scenarios and participant evidence: `<project evidence, scope or unknown>`

## Game Audio Profile

Keep only when `game-audio` is active.

- Active rule/skill: `game_audio.md + game-audio`
- Approved assets, events, emitters, listeners and spatial mapping: `<project evidence, scope or unknown>`
- Bus routing, transitions, voice policy and performance budget: `<project evidence, scope or unknown>`
- Output configurations, fallback cues and device tests: `<project evidence, scope or unknown>`

## Game Visual Effects Profile

Keep only when `game-vfx` is active.

- Active rule/skill: `game_vfx.md + game-vfx`
- Event source, transforms, attachment and timing: `<project evidence, scope or unknown>`
- Visibility, quality tiers, fallback and reduced motion: `<project evidence, scope or unknown>`
- Workload, target hardware, resource budgets and capture method: `<project evidence, scope or unknown>`

## Simulation Core Profile

Keep only when `simulation-core` is active.

- Active rule/skill: `simulation_core.md + simulation-core`
- Intended use, valid regime, governing equations and simplifications: `<project evidence, scope or unknown>`
- State owners, units, frames, initial and boundary conditions: `<project evidence, scope or unknown>`
- Integration, step sizes, event order, precision and error budgets: `<project evidence, scope or unknown>`

## Simulation Validation Profile

Keep only when `simulation-validation` is active. Requires the active `simulation_core.md + simulation-core` pair.

- Active rule/skill: `simulation_validation.md + simulation-validation`
- Decision, observables, operating envelope and acceptance criteria: `<project evidence, scope or unknown>`
- Independent datasets, calibration history and uncertainty: `<project evidence, scope or unknown>`
- Reference solutions, convergence experiments and repeatability: `<project evidence, scope or unknown>`

## Vehicle Dynamics Profile

Keep only when `vehicle-dynamics` is active. Requires the active `simulation_core.md + simulation-core` pair.

- Active rule/skill: `vehicle_dynamics.md + vehicle-dynamics`
- Vehicle configuration, mass, inertia, center of mass and axle geometry: `<project evidence, scope or unknown>`
- Suspension, steering, constraints, braking and attached loads: `<project evidence, scope or unknown>`
- Maneuvers, sensor locations, load cases and comparison data: `<project evidence, scope or unknown>`

## Tire Dynamics Profile

Keep only when `tire-dynamics` is active. Requires the active `simulation_core.md + simulation-core` pair.

- Active rule/skill: `tire_dynamics.md + tire-dynamics`
- Tire construction, pressure, load, surface, temperature and data sources: `<project evidence, scope or unknown>`
- Radius definitions, contact frames, normal and tangential force models: `<project evidence, scope or unknown>`
- Slip conventions, low-speed treatment and validation sweeps: `<project evidence, scope or unknown>`

## Powertrain Simulation Profile

Keep only when `powertrain-simulation` is active. Requires the active `simulation_core.md + simulation-core` pair.

- Active rule/skill: `powertrain_simulation.md + powertrain-simulation`
- Torque and loss maps, speed units, inertia, load paths and bounds: `<project evidence, scope or unknown>`
- Drive and backdrive conventions, ratios, clutch and differential states: `<project evidence, scope or unknown>`
- Transitions, shaft observations and energy checks: `<project evidence, scope or unknown>`

## Terrain Simulation Profile

Keep only when `terrain-simulation` is active. Requires the active `simulation_core.md + simulation-core` pair.

- Active rule/skill: `terrain_simulation.md + terrain-simulation`
- Surface representation, soil state, spatial resolution and boundary conditions: `<project evidence, scope or unknown>`
- Normal and shear response, history, calibration and contact ownership: `<project evidence, scope or unknown>`
- Persistence, streaming, repeated passes and acceptance data: `<project evidence, scope or unknown>`

## Unreal Engine Core Profile

Keep only for `unreal-core`. Use the confirmed project or host build. UE 5.9.0 is the documentation baseline. Other minor lines need separate verification.

- Unreal Engine version: `<5.9.x, exact target patch and source>`
- Active rule/skill: `unreal_core.md + unreal-core`
- Engine distribution and revision: `<Launcher / installed / source or fork, exact patch, build evidence and revision>`
- Project or plugin scope: `<.uproject or .uplugin, optional host, modules, enabled plugins, effective config layers>`
- Runtime contract: `<platforms, targets, worlds, session owners and asynchronous work>`
- Content policy: `<mount roots, Asset Manager scan and cook rules, serialization and migration policy>`
- Diagnostics: `<log categories, development versus shipping policy and approved checks>`

## Unreal Build and Plugins Profile

Keep only for `unreal-build`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_build.md + unreal-build`
- Build matrix: `<host and engine distribution, toolchain, SDK, target names and types, configurations, platform and architecture>`
- Modules and plugins: `<descriptors, Build.cs and Target.cs, loading phases, public exports, third-party binaries, PCH and unity policy>`
- Automation: `<UBT, UAT or BuildGraph entrypoints, node scope, output roots and approved CI stages>`
- Packaging: `<maps, cook and staging rules, packaging format, launch device and deploy permissions>`

## Unreal C++ Profile

Keep only for `unreal-cpp`. Requires independently active `unreal_build.md + unreal-build`, `cpp_20.md + cpp-20`. Keep the C++20 and C++ Core profiles for the affected native targets.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_cpp.md + unreal-cpp`
- Native scope: `<C++20 targets and consumers, effective UBT module flags, compiler and standard library, RTTI, exceptions and ABI>`
- Reflection and API: `<UHT modules, Blueprint consumers, exports, naming and compatibility policy>`
- Runtime ownership: `<GC roots and references, native resources, thread handoff, delegate and timer cleanup>`
- Validation: `<IDE diagnostics provider, generated include context, native builds and Live Coding policy>`

## Unreal Gameplay Profile

Keep only for `unreal-gameplay`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_gameplay.md + unreal-gameplay`
- Lifetime policy: `<game instance, worlds, local players, players and pawns, travel and persistence boundaries>`
- Gameplay ownership: `<mode, rules, authority, controllers, components, subsystem and event owners>`
- Input: `<devices, local player mapping contexts, priorities and UI handoff>`
- Save and validation: `<slots, schema and migration, maps, possession and restart scenarios>`

## Unreal Editor Profile

Keep only for `unreal-editor`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_editor.md + unreal-editor`
- Editor context: `<intended session, project, map, PIE or simulation state, allowed live or commandlet operations>`
- Package policy: `<mount roots, existing dirty packages, version control and lock policy, allowed writes and migration scope>`
- Authoring: `<Editor subsystems and utilities, importer or reimport pipeline, Python plugin and execution boundary>`
- Validation: `<Undo and redo, targeted saves, reload, dependency and visual checks>`

## Unreal Blueprints Profile

Keep only for `unreal-blueprints`. Requires independently active `unreal_editor.md + unreal-editor`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_blueprints.md + unreal-blueprints`
- Graph policy: `<asset and graph scope, parent classes, interfaces, dispatchers, defaults and native API ownership>`
- Authoring route: `<Editor, supported graph toolset and revision policy, permitted structural changes>`
- Verification: `<dependent Blueprints, compile diagnostics, diff, persistence and play scenarios>`

## Unreal Testing Profile

Keep only for `unreal-testing`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_testing.md + unreal-testing`
- Test selection: `<enabled test plugins, LLT and Automation targets, filters, required suites and expected matches>`
- Asset checks: `<Data Validation registrations, fixture packages, maps, supported Editor and commandlet workflows>`
- Session matrix: `<PIE, standalone, packaged, platforms, server and client roles, Gauntlet configuration>`
- Acceptance: `<reports, allowed diagnostics, deadlines, isolated output roots and resource cleanup>`

## Official Unreal MCP Profile

Keep only for `unreal-mcp`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_mcp.md + unreal-mcp`
- Server identity: `<official Unreal MCP, engine/plugin build, approved loopback endpoint and expected project and instance>`
- Client: `<MCP client host, connection scope, exposed capabilities and constraints>`
- Tool policy: `<allowed toolsets and effects, Python policy, save boundaries, live or isolated session and writer coordination>`
- Completion: `<progress, deadline, cancellation, recovery checks and task-owned process policy>`

## Unreal Networking Profile

Keep only for `unreal-networking`. Requires independently active `unreal_gameplay.md + unreal-gameplay`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_networking.md + unreal-networking`
- Network topology: `<standalone, listen or dedicated server, local players, client roles, join and reconnect policy>`
- Replication: `<generic, Replication Graph or explicitly selected Iris, relevancy, ownership, dormancy and update budgets>`
- Movement: `<authority, prediction and reconciliation contract, smoothing and replay>`
- Verification: `<server and client matrix, late join, network emulation settings and restoration>`

## Unreal Gameplay Ability System Profile

Keep only for `unreal-gas`. Requires independently active `unreal_gameplay.md + unreal-gameplay`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_gas.md + unreal-gas`
- Component ownership: `<Ability System Component location, owner and avatar actors, initialization and respawn>`
- Ability policy: `<grant and removal, instancing, execution, cancellation, costs, cooldowns and tags>`
- State and feedback: `<Attribute Sets, effect durations and stacking, cues, replication and prediction where used>`
- Scenarios: `<activation, rejection, interruption, possession change and cleanup>`

## Unreal UI Profile

Keep only for `unreal-ui`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_ui.md + unreal-ui`
- UI stack: `<UMG, Slate, CommonUI, MVVM and actual enabled plugins per surface>`
- Data and ownership: `<local player, model or ViewModel, lifetime, update strategy and subscriptions>`
- Input: `<devices, action routing, focus restoration, navigation, modal and gameplay handoff>`
- Presentation checks: `<resolution and DPI matrix, safe areas, localization, accessibility and performance targets>`

## Unreal Rendering Profile

Keep only for `unreal-rendering`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_rendering.md + unreal-rendering`
- Rendering matrix: `<platform, RHI, feature and shader levels, forward or deferred path, resolution, scalability and device profiles>`
- Feature selection: `<Nanite, Lumen, shadow method, software or hardware ray tracing, post processing and fallback policy>`
- Content and code: `<materials, texture semantics, streaming, shader permutations, PSO handling and render extension scope>`
- Evidence: `<reference camera, lighting and output settings, capture method, GPU budgets and packaged verification>`

## Unreal Animation Profile

Keep only for `unreal-animation`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_animation.md + unreal-animation`
- Animation stack: `<Skeletal Mesh, skeleton, Animation Blueprint or selected UAF setup, plugins, graph and rig boundaries>`
- Motion policy: `<pose sources, montage slots, retarget chains, root motion, curves, events and network ownership>`
- Evaluation: `<worker access, update rate, compression, LODs, bounds and platform budget>`
- Validation: `<representative clips, transitions, source and target rigs, game and debug captures>`

## Unreal Physics Profile

Keep only for `unreal-physics`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_physics.md + unreal-physics`
- Simulation: `<Chaos settings, tick groups, synchronous or asynchronous path, sub-stepping and network policy>`
- Collision: `<object and trace channels, presets, query filters, simple and complex geometry, CCD and events>`
- Bodies and assets: `<Physics Assets, constraints, physical materials, cloth and Geometry Collections>`
- Reproduction: `<frame-rate range, fixtures, initial conditions, acceptable tolerance and debugger policy>`

## Unreal AI Profile

Keep only for `unreal-ai`. Requires independently active `unreal_gameplay.md + unreal-gameplay`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_ai.md + unreal-ai`
- Decision model: `<AIController and possession, Blackboard and Behavior Tree, StateTree schema or Mass processors>`
- Sensing and selection: `<perception settings, stimulus aging, EQS contexts, target selection and update budgets>`
- Movement: `<NavMesh and agent settings, path policy, avoidance, Smart Object reservations>`
- Verification: `<scenarios, seeds where available, diagnostics, population and decision latency budgets>`

## Unreal World Building Profile

Keep only for `unreal-world`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_world.md + unreal-world`
- World structure: `<maps, Level Instances, partition or level streaming, external actor storage and ownership>`
- Runtime loading: `<grids, streaming sources, spatial flags, Data Layer instances and activation policy>`
- Generation: `<HLOD layers, terrain and foliage policy, PCG graph, seeds, generation mode and output roots>`
- Verification: `<approved builder scope, map traversal, platform, cook and visual checks>`

## Unreal Performance Profile

Keep only for `unreal-performance`. Requires independently active `unreal_core.md + unreal-core`.

- Unreal Engine version: `<5.9.x, exact patch as in Unreal Engine Core>`
- Active rule/skill: `unreal_performance.md + unreal-performance`
- Measurement matrix: `<target hardware, build, map and route, scenario, device profile, quality, resolution, sync and thermal state>`
- Metrics: `<project frame budget, percentile and hitch definition, CPU, GPU, memory, streaming or bandwidth goals>`
- Capture policy: `<approved tools and channels, trace ownership, duration, storage, privacy and optional Insights MCP>`
- Comparison: `<baseline, warmup and cache policy, repeat strategy, tolerated variability and correctness checks>`

## Mechanical Geometry Profile

Keep only when `mechanical-geometry` is active. This pair has no required base profile.

- Active rule/skill: `mechanical_geometry.md + mechanical-geometry`
- Authoritative representation and use: `<project-specific / unknown / not applicable>`
- Frames, datums, units and transformation checks: `<project-specific / unknown / not applicable>`
- Dimension register, sources, revision policy and acceptance limits: `<project-specific / unknown / not applicable>`
- Qualitative controls, contacts, clear spaces and affected derivatives: `<when applicable>`

## Reference Reconstruction Profile

Keep only when `reference-reconstruction` is active. Requires the active `mechanical_geometry.md + mechanical-geometry` pair and its dependencies.

- Active rule/skill: `reference_reconstruction.md + reference-reconstruction`
- Subject, date, accepted variants and source priority: `<project-specific / unknown / not applicable>`
- Camera evidence, reference planes and reliable scale anchors: `<project-specific / unknown / not applicable>`
- Withheld views, critical landmarks and discrepancy policy: `<project-specific / unknown / not applicable>`
- For derived inputs: `<original acquisition IDs, shared fit inputs, holdout level and known dependencies>`
- Intended use and required fidelity by region or property: `<when applicable>`
- Permitted departures from the original, including artistic or game simplifications, authority and scope: `<when applicable>`
- Visibility limits, alternative interpretations and treatment of unknowns: `<when applicable>`
- Evidence for both directions of comparison and for affected properties after changes: `<when applicable>`

## Camera Geometry Profile

Keep only when `camera-geometry` is active. Requires the active `reference_reconstruction.md + reference-reconstruction` pair and its dependencies.

- Active rule/skill: `camera_geometry.md + camera-geometry`
- Image sources and grid transformations: `<originals, orientation, crop, resampling, valid region and pixel convention>`
- Calibration and pose: `<projection, lens treatment, camera groups, world frame, axis directions, version and units>`
- Measurements and unknowns: `<planar or spatial controls, parallax, independent scale checks, weak directions and uncertainty>`
- Allowed tools, verification points and withheld observations: `<project-specific or unavailable>`
- For hybrid solutions: `<matched vs predicted or virtual tracks, model/weights, pose priors, scale and independent checks>`

## Photogrammetric Meshing Profile

Keep only when `photogrammetric-meshing` is active. Requires the active `camera_geometry.md + camera-geometry` pair and its dependencies.

- Active rule/skill: `photogrammetric_meshing.md + photogrammetric-meshing`
- Subject and coverage: `<rigid subsets, registered images, masks, depth definition, visibility and excluded regions>`
- Method and resolution: `<solver version, parameters, sampling limits, scale and reproducible settings>`
- For learned surfaces: `<representation, extraction method, inverse normalization, thin features and gaps to verify at each stage>`
- Authorized outputs: `<supported patches, inferred fills, closure policy and permissible repairs>`
- Acceptance: `<surface and completeness checks, free space, independent views, sections and delivery revision>`

## Image-Based Model Fitting Profile

Keep only when `image-based-model-fitting` is active. Requires the active `camera_geometry.md + camera-geometry` pair and its dependencies.

- Active rule/skill: `image_based_model_fitting.md + image-based-model-fitting`
- Intended operation: `<inspection or authorized changes, candidate, evaluation stage and image registration>`
- Constraints and alternatives: `<fixed controls, variable parameters, bounds, priors, shape families and unresolved properties>`
- Observations: `<named features, visible intervals, visibility conflicts, fit inputs and withheld checks>`
- For a connected structure: `<section stations, shared axes and planes, branch order, phase and disputed constraints>`
- Acceptance: `<local residuals, uncertainty, section and gap checks, changes requiring new evidence>`

## Blender Hard Surface Profile

Keep only when `blender-hard-surface` is active. Requires the active `blender_modeling.md + blender-modeling` pair and its dependencies.

- Active rule/skill: `blender_hard_surface.md + blender-hard-surface`
- Feature families, editable sources and required level of detail: `<project-specific / unknown / not applicable>`
- Silhouette, section, shading and tessellation criteria: `<project-specific / unknown / not applicable>`
- Approved evaluated mesh, bake and delivery checks: `<project-specific / unknown / not applicable>`
- Critical roots, transitions, ends, openings, asymmetric details and repeat exceptions: `<when applicable>`
- For recovered profiles: `<datum mapping, section orientation, supported footprint and editable controls>`

## Mechanical CAD Profile

Keep only when `mechanical-cad` is active. Requires the active `mechanical_geometry.md + mechanical-geometry` pair and its dependencies.

- Active rule/skill: `mechanical_cad.md + mechanical-cad`
- Native system, version, kernel, units and authoritative model: `<project-specific / unknown / not applicable>`
- Parameters, design configurations and rebuild checks: `<project-specific / unknown / not applicable>`
- For reverse engineering: `<support surfaces, trim loops, adjacency, unresolved ends and authorized edit tests>`
- Exchange formats, healing authorization and mesh deviation limits: `<project-specific / unknown / not applicable>`

## Mechanical Assemblies Profile

Keep only when `mechanical-assemblies` is active. Requires the active `mechanical_geometry.md + mechanical-geometry` pair and its dependencies.

- Active rule/skill: `mechanical_assemblies.md + mechanical-assemblies`
- Component revisions, configurations and fixed frame: `<project-specific / unknown / not applicable>`
- Joints, limits, coupled motion and intentional contacts: `<project-specific / unknown / not applicable>`
- For multi-state views: `<fixed anchors, local part frames, observed poses, variant and deformation exclusions>`
- Clearance requirements, uncertainty, inspection method and coverage: `<project-specific / unknown / not applicable>`

## ESKD Drawings Profile

Keep only when `eskd-drawings` is active. This pair has no required base profile.

- Active rule/skill: `eskd_drawings.md + eskd-drawings`
- Jurisdiction, issue date, applicable editions, amendments and early adoption basis: `<project-specific / unknown / not applicable>`
- Purpose, document kind, identifiers, template and approval status: `<project-specific / unknown / not applicable>`
- Geometry authority, dimension sources, drawing stages and revision tracking: `<project-specific / unknown / not applicable>`
- Native sheets, requested exchange files, print checks and release criteria: `<project-specific / unknown / not applicable>`

## Blender Core Profile

Keep only when Blender Core is active. Select one supported line and the exact pair. Existing `Blender 5.2 Core Profile` sections remain valid for 5.2. Use that same choice for modeling, materials, rigging and engine export. Keep the existing execution policy when the optional fields below are absent.

- Blender enabled: `<yes/no>`
- Blender version source: `<project pin / live bpy.app.version / executable / standalone module / project-specific>`
- Blender version: `<5.2.x LTS / 5.3.x / exact patch within the selected line>`
- Priority verified baseline: `<5.2.2 LTS for 5.2 / actual verified project build / none>`
- Blender execution policy (optional): `<live Editor / direct background CLI / standalone bpy / per-task mapping of targets to allowed modes>`
- Required .blend reader versions (optional): `<versions and compatibility checks / none>`
- Blender Project settings (optional, 5.3): `<root, path variables, asset libraries and OCIO source / none>`
- Blender executable source: `<PATH / explicit local path / project-specific / none>`
- Embedded Python version source: `<sys.version_info in Blender / project-specific / none>`
- Standalone `bpy` package policy: `<embedded Python in Editor and CLI / external interpreter and compatible module / none>`
- Blender source asset roots: `<paths / project-specific / none>`
- Scene/unit policy: `<meters / Blender units + explicit scale / project-specific / none>`
- Data ownership policy: `<local/shared/library-linked / project-specific / none>`
- Save/overwrite policy: `<explicit target only / project-specific / none>`
- Active Blender core rule/skill: `<blender_core.md + blender-core / none>`

## Blender Modeling Profile

Keep only when `blender-modeling` is active. This profile requires the active Blender core pair.

- Blender modeling enabled: `<yes/no>`
- Modeling asset categories: `<environment / props / characters / vehicles / modular kits / mixed / project-specific / none>`
- Topology policy: `<project-specific / none>`
- Modifier/evaluated-geometry policy: `<non-destructive source + export evaluation / apply selectively / project-specific / none>`
- Transform/origin/pivot policy: `<project-specific / none>`
- Normals/smoothing policy: `<project-specific / none>`
- UV map naming/ownership policy: `<project-specific / none>`
- UV seam/overlap/packing policy: `<project-specific / none>`
- Texel-density policy: `<value/source / project-specific / none>`
- High/low/cage/collision naming policy: `<project-specific / none>`
- Source LOD policy: `<authored / generated later / mixed / project-specific / none>`
- Geometry Nodes export policy: `<realize/evaluate / source-only / project-specific / none>`
- Review scope by stage for brief or source fidelity, geometry, topology, appearance and target use: `<when applicable>`
- Active Blender modeling rule/skill: `<blender_modeling.md + blender-modeling / none>`

## Blender Materials And Texturing Profile

Keep only when `blender-materials-texturing` is active. This profile requires the active Blender core pair.

- Blender materials/texturing enabled: `<yes/no>`
- Blender lookdev render engine: `<Cycles / Eevee / mixed / project-specific / none>`
- For photographic texture transfer: `<registered sources, visibility, seam/lighting treatment, permitted fills and verification>`
- Material authoring baseline: `<Principled BSDF / project-specific node groups / mixed / none>`
- Texture source/output roots: `<paths / project-specific / none>`
- Color-management policy: `<project-specific / none>`
- Color texture space policy: `<sRGB/managed / project-specific / none>`
- Data texture space policy: `<Non-Color / project-specific / none>`
- Texture format/bit-depth policy: `<project-specific / none>`
- Texture resolution policy: `<project-specific / none>`
- Normal-map convention: `<OpenGL / DirectX / importer conversion / project-specific / none>`
- Channel-packing convention: `<R/G/B/A mapping / project-specific / none>`
- Baking engine/passes policy: `<Cycles + declared passes / project-specific / none>`
- Bake cage/ray/margin policy: `<project-specific / none>`
- Packed versus external image policy: `<external project assets / packed source / mixed / project-specific / none>`
- Active Blender materials/texturing rule/skill: `<blender_materials_texturing.md + blender-materials-texturing / none>`

## Blender Rigging And Animation Profile

Keep only when `blender-rigging-animation` is active. This profile requires the active Blender core pair.

- Blender rigging/animation enabled: `<yes/no>`
- Rig categories: `<characters / creatures / props / mechanical / mixed / project-specific / none>`
- Authoring rig versus export/deform rig policy: `<same rig / separate export rig / project-specific / none>`
- Bone naming/orientation policy: `<project-specific / none>`
- Runtime deform-bone policy: `<project-specific / none>`
- Skin influence/weight policy: `<project-specific / none>`
- Constraint/IK/FK/driver policy: `<authoring-only + bake runtime motion / project-specific / none>`
- Shape Key policy: `<enabled + topology frozen / disabled / project-specific / none>`
- Action/Action Slot naming policy: `<project-specific / none>`
- NLA usage policy: `<project-specific / none>`
- Animation FPS source: `<scene / project-specific / none>`
- Clip/action packaging policy: `<multiple actions / separate export files / mixed / project-specific / none>`
- Root-motion authoring policy: `<project-specific / none>`
- Active Blender rigging/animation rule/skill: `<blender_rigging_animation.md + blender-rigging-animation / none>`

## Official Blender Lab MCP Profile

Keep only when the official Blender Lab MCP is active. This profile does not apply to third-party projects with similar `blender-mcp` names.

- Blender MCP enabled: `<yes/no>`
- MCP implementation: `<official Blender Lab MCP / none>`
- MCP version/source: `<1.0.3 / exact tag or pinned revision / project-specific / none>`
- Blender MCP target (optional): `<match active Blender Core / independently identified 5.2.x LTS or 5.3.x inspection target>`
- Priority verified baseline: `<1.0.3 + Blender 5.2.2 LTS for 5.2 / actual verified project combination / none>`
- MCP server source/install scope: `<project-local ignored runtime / user-local / managed tool / project-specific / none>`
- MCP client/scope: `<Codex project-local / Kimi Code project-local / Kilo Code project-local / global / preconfigured / none>`
- MCP transport: `<stdio / project-specific / none>`
- Blender add-on host/port source: `<localhost:9876 / local config / project-specific / none>`
- Bridge network policy: `<loopback-only / project-specific / none>`
- Live Editor target policy: `<current intended Blender session / explicit file/session selection / project-specific / none>`
- Live Editor preference: `<live first / project-specific / none>`
- Dedicated inspection/docs/screenshot tool policy: `<inspect first and match documentation to the runtime / project-specific / none>`
- `execute_blender_code` policy: `<bounded authoring + structured result + validation / forbidden / project-specific>`
- Weak-sandbox security policy: `<not a security boundary / project-specific / none>`
- Background/CLI fallback policy: `<explicit background jobs only, verify binary and input revision / project-specific / none>`
- MCP/add-on install/upgrade/config policy: `<explicit local-environment authorization only / project-specific>`
- Active Blender MCP rule/skill: `<blender_mcp.md + blender-mcp / none>`

## Blender → Unity Asset Pipeline Profile

Keep only when `blender-unity` is active. Use the Blender Core version for asset preparation. Unity profiles own import and runtime state in Unity 6.3 / `6000.3.x`.

- Blender → Unity enabled: `<yes/no>`
- Blender version source: `<Blender Core 5.2.x LTS or 5.3.x, exact patch and exporter checked at runtime>`
- Unity Editor version source: `<ProjectSettings/ProjectVersion.txt / project-specific / none>`
- Unity Editor version: `<6000.3.x / exact version / none>`
- Priority verified baseline: `<Blender 5.2.2 LTS + Unity 6000.3.24f1 for 5.2 / actual verified project combination / none>`
- Unity render pipeline: `<Built-in / URP / HDRP / custom / project-specific / none>`
- Target platforms: `<list / project-specific / none>`
- Blender source format: `<.blend / project-specific / none>`
- Model interchange format: `<FBX / project-specific / none>`
- Physical scale policy: `<1 meter = 1 Unity unit / project-specific / none>`
- Axis conversion policy: `<FBX exporter + Unity importer / project-specific / none>`
- FBX preset/source: `<project preset / documented settings / project-specific / none>`
- FBX `bake_space_transform` policy: `<disabled unless specifically validated / project-specific / none>`
- Modifier export policy: `<evaluated/apply selectively + Shape Key compatibility / project-specific / none>`
- Normals/tangents policy: `<import / calculate / mixed / project-specific / none>`
- Unity UV ownership policy: `<UV0 textures / UV1 lightmap / importer-generated / project-specific / none>`
- Texture transfer policy: `<external Unity assets / project-specific / none>`
- Roughness → Smoothness policy: `<invert/pack according to active shader / project-specific / none>`
- Unity normal-map convention/import policy: `<project-specific / none>`
- Unity material/shader ownership: `<Unity Materials + Shader Graph/HLSL / project-specific / none>`
- Unity rig type: `<Generic / Humanoid / Legacy / project-specific / none>`
- Animation packaging: `<same FBX / Model@clip FBX / mixed / project-specific / none>`
- Unity root-motion policy: `<project-specific / none>`
- Blend Shape import policy: `<enabled / disabled / project-specific / none>`
- LOD naming policy: `<_LOD0/_LOD1/... / project-specific / none>`
- LOD transition/budget source: `<project/performance profile / project-specific / none>`
- Unity import validation workflow: `<live unity-cli/MCP / Editor/manual / batch / project-specific / none>`
- Round-trip diagnostic policy: `<only for exporter/data-loss diagnostics / project-specific / none>`
- Required Blender base rule/skill: `<blender_core.md + blender-core / none>`
- Active Blender → Unity rule/skill: `<blender_unity.md + blender-unity / none>`
- Optional active Blender authoring overlays: `<blender-modeling / blender-hard-surface / blender-materials-texturing / blender-rigging-animation / blender-mcp / none>`
- Optional active Unity overlays: `<unity-editor / unity-cli / none>`


## Blender → Unreal Engine Profile

Keep only for `blender-unreal`. Requires independently active `blender_core.md + blender-core`. Blender owns export preparation. Select UE materials separately for destination work.

- Unreal Engine version: `<5.9.x, exact target patch and source>`
- Active rule/skill: `blender_unreal.md + blender-unreal`
- Blender release: `<match Blender Core 5.2.x LTS or 5.3.x, exact patch and exporter implementation>`
- Destination: `<UE project or documented delivery contract, target build, importer, owning team and platforms>`
- Interchange: `<source .blend and selected objects, FBX / glTF / USD, preset, units, axes, pivots and transform ownership>`
- Mesh and surface: `<normals, UVs, textures, channels, collision, LODs, Nanite and material mapping>`
- Rig and validation: `<skeleton, bind pose, influence policy, morph targets, root motion, clip ranges and import or reimport evidence>`

## Go Profile

Keep only when Go is active. The base Go pair is framework-neutral.

- Go enabled: `<yes/no>`
- Go module/workspace source: `<go.mod / go.work / module directories / none>`
- Effective Go language version: `<go.mod go directive + runtime verification / none>`
- Toolchain policy: `<go.mod toolchain / pinned CI toolchain / project-specific / none>`
- Target OS/architectures: `<matrix / none>`
- CGO policy: `<enabled / disabled / conditional by platform / none>`
- Dependency integrity/change policy: `<go.mod + go.sum / vendor / project-specific / none>`
- Formatter/linter source: `<gofmt + go vet / golangci-lint config / other / none>`
- gopls language-server integration (optional, selected once): `<disabled / existing official MCP detached (stdio) / approved attached MCP (live LSP + local endpoint) / existing LSP client / CLI fallback>`
- gopls executable/version and configured connection: `<verified gopls version + exact client/tool source / none>`
- gopls workspace/build/analysis settings: `<roots + saved-buffer policy + build tags/GOOS/CGO + configured analyses/source / none>`
- gopls diagnostics/acceptance policy: `<affected files and workspace scope + selected analyzer/severity blocking criteria + new-vs-existing findings + report-on-unavailable / none>`
- gopls permitted tool side effects: `<local cache and go list/module network/telemetry policy + explicit approval for listener/editor writes / none>`
- Runtime diagnostics and memory ownership policy (optional): `<protected pprof / runtime metrics / OS+CGO monitoring / project-specific / none>`
- Delve terminal debugging policy (optional): `<disabled / approved isolated dlv debug and/or test + version/OS/arch check + persistent stdin / project-specific>`
- Delve target process / attachment policy: `<local launched targets only / individually approved attach / disabled>`
- Debug build artifacts and cleanup: `<approved temporary path and owner / none>`
- Application startup/shutdown policy (optional): `<CLI/no-service / service-owned dependencies + signal + drain + deadline / project-specific / none>`
- Health/readiness/listener policy (optional): `<none / explicitly selected endpoints and semantics>`
- Module/build provenance and output policy: `<versioned modules + build tags + target GOOS/GOARCH/CGO + artifact locations / project-specific / none>`
- Performance/PGO policy (optional): `<none / approved benchmarks and profile source + output/retention + baseline build flags>`
- Idiomatic design and review sources: `<project conventions + versioned Go spec/release notes + go-core references / project-specific / none>`
- Active Go rule/skill: `<go_core.md + go-core / none>`

## Go CGO Profile

Keep only for the exact go_cgo.md + go-cgo pair. Requires independently active go_core.md + go-core and c_core.md + c-core. Validate the full dependency closure before use. This section supplements the Go Profile and C Core Profile; reference their verified settings instead of duplicating them. Presence of CGO or a native dependency does not activate materials. Keep actual contracts/paths and use none/not applicable for unused mechanisms; unknown required information is unresolved, not none.

- Boundary direction and scope: <Go to C / C to Go / both + owned binding paths, native callers>
- Effective Go/C toolchains, dialect and target matrix: <Go Profile + C Core Profile + actual SDK/sysroot/target-specific overrides>
- CGO build mode/linkage and native dependencies: <verified executable / c-shared / c-archive + tags, compiler/linker flags, dependency versions and loader/ABI>
- C ABI / authoritative headers and exports: <actual header/symbol/type/error/output contracts + consumer paths>
- Memory ownership and pointer retention: <allocator/release, borrowed/owned/transferred, bounds, pinning/copy and lifetime contracts>
- Handle and callback lifecycle: <token/context ownership, register/unregister/drain, failure semantics / none>
- Native threads, reentrancy, TLS/signals: <thread/lock/attachment/handler contracts / none>
- Blocking calls and cancellation: <actual interrupt/ack/join contract and concurrency bounds / none>
- FD and OS handle ownership: <borrow/dup/transfer + close/failure and platform specifics / none>
- Runtime/library and component lifecycle: <host/loader/residence + actual start/stop/drain/exit contracts / none where not applicable>
- Error/panic boundary: <status/errno/output ownership + defined failure/recovery policy>
- Performance requirements: <baseline workload, measurable targets, authorized profiling/benchmark commands / none>
- Pointer validation and native diagnostics: <approved supported cgo checks, race/sanitizer builds and scope / none with reason if disabled>
- ABI/foreign-thread/lifecycle/FD acceptance and leak checks: <real native caller, selected target runners and applicable failure/concurrency/resource checks + commands and output cleanup>
- Active CGO rule/skill: <go_cgo.md + go-cgo / none>

## Go Application Context And Data Disclosure Policy

This section is a **single, owner-approved project policy**, chosen once when enabling `go-security` or `go-observability` (or when the Go HTTP client deliberately logs sensitive fields). It is **not** a per-task risk-assessment worksheet. Subsequent tasks read the selected values unchanged. If an entry is missing or verified deployment reality contradicts it, the agent reports the exact mismatch and requests an explicit profile revision; it must not silently reclassify the application or rewrite logging rules.

Keep only the applicable fields in the final `AGENT_PROJECT.md`, with actual values instead of these placeholders.

- Policy selection and owner approval: `<approved once + decision source / unresolved>`
- Application role: `<personal-local / desktop / internal service / public service / library / other explicitly selected role>`
- Effective exposure and trust boundary: `<local-only / LAN / VPN / internet / mixed + trusted actors + real interfaces>`
- Protected assets and deliberately accepted risks: `<explicit asset/risk contracts / none>`
- Required security controls and intentionally omitted controls: `<explicit project decisions / none>`
- Application-owned log capture mode: `<full / masked / selective / disabled>`
- Exact log field categories: `<auth tokens, other credentials, headers, request/response payloads, identifiers, errors: each full/masked/omitted as applicable>`
- Masking or omission format when selected: `<explicit algorithm/field mapping / not applicable>`
- Log sinks, readers, retention and lifetime: `<destinations/access/retention / none>`
- External log/trace/metric export: `<none / specific approved sinks and allowed data categories>`
- Agent/PR/CI disclosure: `<separate explicit authorization and data scope; not inherited from application logging>`
- Profile change policy: `<explicit owner decision only; report contradictions without silent edits>`

Selecting `full` for particular application-owned fields expressly permits their full values, including complete tokens when the owner requests them. `go-security` and `go-observability` must obey this **same** configuration and not impose conflicting redaction defaults. No application-log setting automatically authorizes sharing its contents with the assistant's output, GitHub or third-party telemetry.

## Go Testing Profile

Keep only when Go testing is selected.

- Go testing enabled: `<yes/no>`
- Test runner: `<go test / project-specific / none>`
- Unit test package/path policy: `<paths / project-specific / none>`
- Integration test boundary: `<real database / local service / test containers / project-specific / none>`
- E2E boundary: `<real HTTP / process / worker / none / project-specific>`
- HTTP test boundary: `<httptest recorder / httptest server / project-specific / none>`
- Race detector support and command: `<supported toolchain/platform + command / none>`
- Focused terminal Delve test policy (optional): `<dlv test <package> -- -test.run <regex> with safe isolated target and interactive stdin / none>`
- Parallel/shuffle policy: `<isolation and command / none>`
- Statement coverage enabled: `<yes (recommended for new Go projects) / explicit owner-approved exception: disabled + reason>`
- Statement coverage minimum: `<85% default floor / greater project-selected percentage / explicit owner-approved exception below 85% + reason>`
- Covered production package set and exclusions: `<complete module packages / explicit package patterns + exclusions and reasons>`
- Coverage execution command and environment: `<approved go test -count=1 -coverprofile=<output> <full package scope> + declared tags/CGO/integration boundary / none if explicitly disabled>`
- Coverage profile artifact path and retention: `<approved temporary/CI-artifact path + cleanup policy / none if disabled>`
- Coverage gate implementation: `<project-declared exact weighted statement-count threshold checker and CI/local command / missing: report not enforced>`
- Coverage reporting and comparison baseline (optional): `<aggregate numerator/denominator + displayed percentage + configured threshold + PASS/FAIL + comparable baseline source / none>`
- Fuzz budget and targets: `<bounded command/targets / none>`
- Test data and environment isolation: `<t.TempDir / file DB / ports / secrets / project-specific>`
- Leak/lifecycle regression policy (optional): `<cancellation/cleanup/repeated lifecycle / approved goleak / none>`
- Benchmark regression policy (optional): `<none / representative datasets + repeat-count + baseline/variant matrix + artifact path>`
- Active Go testing rule/skill: `<go_testing.md + go-testing / none>`


## Go Observability Profile

Keep only if the project activates the exact `go_observability.md + go-observability` pair. Requires `go-core`. Read the already selected Go Application Context And Data Disclosure Policy; do not duplicate or reassess it on each task.

- Go observability enabled: `<yes/no>`
- Logging backend/source and effective Go version: `<log/slog Go 1.21+ / existing project logger / none>`
- Structured event/level/key and correlation policy: `<contract / none>`
- Logging data disclosure: `<reference the shared Go Application Context And Data Disclosure Policy>`
- Metrics/tracing: `<disabled / exact selected OTel modules and versions / project-specific>`
- Enabled signal/exporters/sinks/sampling and metric-cardinality policy: `<explicit selected config / none>`
- Telemetry ownership, flush/shutdown and artifact policy: `<composition root + bounded timeout / none>`
- Isolated instrumentation and export validation commands: `<commands / none>`
- Active Go observability rule/skill: `<go_observability.md + go-observability / none>`

## Go Security Profile

Keep only if the exact `go_security.md + go-security` pair is selected. Requires `go-core`. Application role, accepted risks, omitted controls and log disclosure are configured **once** in the shared Go Application Context And Data Disclosure Policy.

- Go security enabled: `<yes/no>`
- Required technical controls and relevant code surfaces: `<reference shared policy + scoped implementation boundaries>`
- Vulnerability/advisory review policy: `<official Go vulnerability database / approved installed govulncheck / none>`
- Approved test/review/exception procedure: `<project-owned commands and accepted risks / none>`
- Shared application logging contract: `<reference the shared Go Application Context And Data Disclosure Policy>`
- Active Go security rule/skill: `<go_security.md + go-security / none>`

## Go HTTP Client Profile

Keep only for the exact `go_http_client.md + go-http-client` pair. Requires `go-core`. Covers **outgoing** HTTP; Huma is an independent server-side profile.

- Go HTTP client enabled: `<yes/no>`
- Client stack/Go version: `<net/http / already approved client + version / none>`
- Remote API origins/contracts and auth source: `<explicit trusted destinations and protocol versions / none>`
- Shared Client/Transport owner and pool/proxy/TLS policy: `<composition root + project settings / none>`
- Context/deadline and bounded response policy: `<per-call budget + max bytes + expected statuses / none>`
- Redirect and replay policy: `<approved origins/methods / none>`
- Retries: `<disabled / specific idempotent operations + attempts + total budget + backoff and Retry-After>`
- HTTP request/response logging: `<reference shared Go Application Context And Data Disclosure Policy if enabled>`
- Disposable HTTP client tests/validation commands: `<httptest + commands / none>`
- Active Go HTTP client rule/skill: `<go_http_client.md + go-http-client / none>`

## Go Local Cache — Otter v2 Profile

Keep only if the target project explicitly selects **single-process** local cache through `github.com/maypok86/otter/v2`. This profile is independent of the Go NATS KV profile and does not imply a multi-tier cache. An enabled profile must name the exact active rule/skill pair.

- Go local cache enabled: `<yes/no>`
- Local cache library and module: `<github.com/maypok86/otter/v2 / none>`
- Otter module version source: `<go.mod + go.sum / none>`
- Otter/Go runtime compatibility: `<selected module's go requirement + installed/CI toolchain evidence / none>`
- Cached domain/read paths: `<paths / none>`
- Cache owner and lifecycle: `<application composition root + StopAllGoroutines policy / project-specific / none>`
- Cache size policy: `<MaximumSize / MaximumWeight + Weigher / project-specific / none>`
- Expiration policy: `<ExpiryWriting / ExpiryAccessing / project-specific / none>`
- Loader and refresh policy: `<none / loader / loader + reviewed refresh / project-specific>`
- Key, value DTO, privacy and schema-version policy: `<policy / none>`
- Invalidation and staleness policy: `<post-commit + bounded stale policy / none>`
- Metrics, error/fallback and memory policy: `<policy / none>`
- Local cache test command and isolation: `<command + fixture / none>`
- Active local cache rule/skill: `<go_local_cache.md + go-local-cache / none>`

## Go NATS JetStream KV Cache Profile

Keep only if the target project explicitly selects `github.com/nats-io/nats.go/jetstream` for a reconstructible **distributed cache**. No Redis/GoCache adapter or local cache layer is implied. A complete enabled profile must name the exact active rule/skill pair.

- Go NATS KV cache enabled: `<yes/no>`
- NATS Go client module/version source: `<go.mod + go.sum / none>`
- Go toolchain compatibility: `<selected nats.go go requirement + installed/CI toolchain evidence / none>`
- NATS Server version source / JetStream enabled: `<verified deployed version + JetStream status / none>`
- NATS target account/domain/environment and connection source: `<source / none>`
- Auth/TLS and credential source: `<source / none>`
- Bucket name and owner: `<name source + infrastructure-managed / application-managed / test-managed / none>`
- Bucket provisioning/reconciliation authorization: `<bind-only / explicitly reviewed application-owned / isolated tests / none>`
- Bucket config source/verification: `<TTL, History, MaxBytes, MaxValueSize, Replicas, Storage, LimitMarkerTTL / none>`
- Key namespace and privacy scope: `<schema-version + tenant/user/role + input encoding / none>`
- Value codec and schema evolution: `<versioned JSON / MessagePack / project-specific / none>`
- Read-after-write / staleness / CAS policy: `<bounded consistency contract / none>`
- Cache miss and outage/retry policy: `<fallback, timeout, backoff, observations / none>`
- Invalidation policy: `<key Delete after authoritative commit / versioned key / other reviewed policy / none>`
- Watchers and lifecycle: `<disabled / explicit bounded watchers with Stop and recovery / none>`
- Connection owner: `<shared nats.Conn at application lifecycle / project-specific / none>`
- Disposable integration-test server/bucket and command: `<isolated server + unique test bucket + command / none>`
- Active NATS KV rule/skill: `<go_nats_kv_cache.md + go-nats-kv-cache / none>`

## Go Huma v2 Profile

Keep only when the selected module is `github.com/danielgtaylor/huma/v2`. Verify the pinned module's Go minimum (current public Huma documentation requires Go 1.26+). Huma v1 and v2 are not interchangeable.

- Huma v2 enabled: `<yes/no>`
- Huma module version source: `<go.mod + go.sum / none>`
- Huma-compatible Go toolchain evidence: `<module requirements + CI/runtime / none>`
- Router and adapter: `<http.ServeMux + humago / chi + humachi / other supported adapter / none>`
- App composition and route registration entrypoint: `<path / none>`
- API version/prefix and operation ID policy: `<policy / none>`
- Schema and request/response DTO policy: `<typed API structs, tags, validation/optional fields / none>`
- HTTP error and auth policy: `<domain mapping, RFC 9457/custom, middleware / none>`
- OpenAPI and docs exposure policy: `<paths/public/private/disabled + contract check / none>`
- Test policy for Huma HTTP/OpenAPI: `<humatest / httptest / project-specific / none>`
- Active Huma rule/skill: `<go_huma_v2.md + go-huma-v2 / none>`

## Go GORM Profile

Keep only when GORM is the active ORM. Backend-specific migrations require their own profile.

- GORM enabled: `<yes/no>`
- GORM version source: `<go.mod + go.sum / none>`
- GORM API style: `<Traditional / Generics (requires compatible version) / mixed with rationale / none>`
- Repository/model location and ownership: `<paths / none>`
- GORM transaction owner: `<service unit of work / project-specific / none>`
- Error translation: `<repository/domain errors + optional TranslateError / none>`
- Database-specific overlay: `<go-gorm-sqlite-goose / other / none>`
- Active GORM rule/skill: `<go_gorm.md + go-gorm / none>`

## Go SQLite + GORM + Goose Profile

Keep only for the **exact combined stack** SQLite + GORM + Goose v3. Do not enable merely because Go or GORM exists. This profile requires the active Go base and GORM base pairs; optional Go testing and Huma profiles remain independent.

- Go SQLite GORM Goose enabled: `<yes/no>`
- Database toolkit/ORM: `<GORM / none>`
- Database backend: `<SQLite / none>`
- Migration owner/tool: `<Goose v3 as sole production schema owner / none>`
- GORM SQLite dialect/module version source: `<gorm.io/driver/sqlite + go.mod / alternate approved / none>`
- Runtime SQLite driver/CGO and version evidence: `<mattn/go-sqlite3 + CGO / approved pure-Go alternative + version / none>`
- Goose CLI or library: `<CLI / library + Provider / none>`
- Goose module/tool version source: `<go.mod / pinned go tool / pinned CLI binary / none>`
- Goose SQLite driver/version evidence: `<verified CLI sqlite3 driver / declared library driver / none>`
- SQLite feature parity across runtime/migration drivers: `<sqlite_version(), compile options, tested features / none>`
- Migration path and versioning policy: `<path + timestamp/sequential / none>`
- Migration execution owner/timing: `<single deploy job / declared single-owner startup / none>`
- Applied migration immutability and recovery: `<policy / none>`
- Production backup, rollback and destructive migration policy: `<policy / none>`
- SQLite DSN, file location and connection setup owner: `<source / none>`
- Foreign-key enforcement on every connection: `<driver/connection init + runtime verification / none>`
- Busy timeout, journal mode/WAL, pooling: `<values/policy and verification / none>`
- SQLite runtime write/worker/process policy: `<short transactions + ownership + deployment assumptions / none>`
- Integration-test DB and migration command: `<temporary file-backed DB, actual Goose runner / none>`
- Active SQLite/GORM/Goose rule/skill: `<go_gorm_sqlite_goose.md + go-gorm-sqlite-goose / none>`

## Python Profile

Keep only when Python is active.

- Python enabled: `<yes/no>`
- Python version: `<version constraint / none>`
- Dependency manager: `<poetry / uv / pip / none / other>`
- Python package mode: `<package / non-package / project-specific / none>`
- Virtual environment policy: `<.venv / project-specific / none>`
- Source layout: `<src / flat / mixed / project-specific / none>`
- Active Python base skill: `<python-core / none>`

## Python Testing Profile

Keep only when Python tests are active.

- Python testing enabled: `<yes/no>`
- Test runner: `<pytest / project-specific / none>`
- Pytest configuration source: `<pyproject.toml / pytest.ini / setup.cfg / tox.ini / none>`
- Pytest test paths/patterns source: `<tool.pytest.ini_options / project-specific / none>`
- Pytest import mode: `<importlib / prepend / append / project-specific / none>`
- Async test plugin: `<pytest-asyncio / project-specific / none>`
- Asyncio mode / loop scope source: `<pyproject.toml / project-specific / none>`
- Coverage tool: `<pytest-cov / coverage.py / project-specific / none>`
- Coverage configuration source: `<pyproject.toml / .coveragerc / setup.cfg / none>`
- Coverage branch tracking: `<yes/no/project-specific/none>`
- Coverage fail-under: `<number / project-specific / none>`
- Parallel test execution enabled: `<yes/no>`
- Parallel test plugin: `<pytest-xdist / none>`
- Parallel test command: `<python -m pytest -n auto / project-specific / none>`
- Serial rerun command for parallel failures: `<python -m pytest -n 0 / project-specific / none>`
- xdist distribution mode: `<load / loadscope / loadfile / loadgroup / worksteal / project-specific / none>`
- Worker resource isolation policy: `<isolated tmp_path/db/cache/ports per worker / project-specific / none>`
- Active Python testing skill: `<python-testing / none>`

## Python FastAPI Profile

Keep only when FastAPI is active.

- FastAPI enabled: `<yes/no>`
- App entry point: `<path / none>`
- Router layout: `<path or convention / none>`
- Dependency injection policy: `<Depends / factory functions / container / project-specific / none>`
- Schema/model policy: `<Pydantic / project-specific / none>`
- Background task policy: `<BackgroundTasks / worker queue / project-specific / none>`
- Active FastAPI rule/skill: `<python_fastapi.md + python-fastapi-expert / none>`

## Python Cashews Cache Profile

Keep only when Python caching through `cashews` is active. This profile and the `python_cashews_cache.md + python-cashews-cache` pair do not apply to `functools`, `cachetools`, direct Redis clients, NATS JetStream Key/Value, or another cache library. Use the separate Python NATS KV Cache Profile and `python_nats_kv_cache.md + python-nats-kv-cache` for direct distributed caching through `nats-py` and NATS JetStream KV.

- Python cashews cache enabled: `<yes/no>`
- Cache library: `cashews`
- Cache backend: `<Redis / memory / process-local / project-specific / none>`
- Cache lifecycle owner: `<FastAPI lifespan / app resource manager / CLI / worker / project-specific / none>`
- Cache key scope policy: `<tenant/user/role/filter/pagination/schema-version / project-specific / none>`
- Cache invalidation policy: `<post-commit tags / exact key delete / TTL-only immutable data / project-specific / none>`
- Active Python cashews cache rule/skill: `<python_cashews_cache.md + python-cashews-cache / none>`
- If FastAPI is active, use FastAPI rule/skill for app wiring and API behavior: `<yes/no/not applicable>`

## Python NATS KV Cache Profile

Keep only when distributed Python caching through `nats-py` and NATS JetStream Key/Value is active. This profile does not activate Core NATS messaging, JetStream consumers, Object Store, distributed locking, or the `cashews`-specific `python-cashews-cache` profile.

The specialized section activates the NATS KV cache rule/skill pair only when it is enabled, names the exact pair, and declares all required connection, bucket, consistency, outage, and batch policies. Missing values, `none`, or a disabled section make the profile invalid.

- Python NATS KV cache enabled: `<yes/no>`
- Cache technology: `NATS JetStream Key/Value`
- Python client library: `nats-py`
- `nats-py` version source: `<pyproject.toml / lockfile / project-specific / none>`
- NATS server version source: `<deployment config / runtime diagnostics / project documentation / none>`
- JetStream enabled: `<yes/no>`
- NATS instance/environment: `<instance name + prod/stage/dev/test / none>`
- NATS account/domain: `<account + domain / project-specific / none>`
- Connection settings source: `<settings provider / project-root .env / secret manager / none>`
- Authentication source: `<credentials file / NKey/JWT / user/password / token / secret manager / project-specific / none>`
- TLS verification source: `<settings provider / secret manager / project-specific / none>`
- Shared NATS client lifecycle owner: `<FastAPI lifespan / app resource manager / CLI / worker / project-specific / none>`
- Bucket name source: `<settings field / project-specific / none>`
- Bucket ownership: `<infrastructure-managed / application-managed / test-managed / none>`
- Bucket provisioning policy: `<validate-only / create-if-missing / reconcile-approved-fields / none>`
- Bucket history: `<1 / project-specific / none>`
- Bucket TTL policy: `<duration / separate buckets by TTL class / none>`
- Bucket storage: `<memory / file / project-specific / none>`
- Bucket replicas: `<1 / 3 / project-specific / none>`
- Bucket placement: `<placement / project-specific / none>`
- Bucket maximum bytes: `<number / project-specific / none>`
- Maximum encoded value size: `<number / project-specific / none>`
- Direct read policy: `<enabled / disabled / project-specific / none>`
- Read-after-write requirement: `<not required / leader-consistent path / project-specific / none>`
- Cache key scope and schema version: `<tenant/user/role/filter/pagination/locale/feature/schema policy / none>`
- Value codec/schema: `<JSON / bytes / text / project-specific / none>`
- Concurrency policy: `<unconditional put / create / revision CAS / project-specific / none>`
- CAS retry policy: `<bounded attempts / no retry / project-specific / none>`
- Cache invalidation policy: `<exact delete / aggregate replace / namespace version / generation pointer / watch-assisted L1 / project-specific / none>`
- Authoritative fallback source: `<database / external API / computed source / project-specific / none>`
- Cache outage policy: `<fallback to source / fail operation / bounded bypass / feature-specific / none>`
- Unverified write policy: `<read-back marker check / expose unverified / no automatic retry / project-specific / none>`
- Bulk operations enabled: `<yes/no>`
- Maximum bulk item count: `<number / project-specific / none>`
- Maximum bulk encoded bytes: `<number / project-specific / none>`
- Bulk concurrency limit: `<number / project-specific / none>`
- Bulk timeout/deadline policy: `<policy / none>`
- Bulk partial completion policy: `<allowed / forbidden / operation-specific / none>`
- Per-key bulk result required: `yes`
- Duplicate-key policy: `<reject / deterministic collapse / none>`
- Bulk CAS retry policy: `<bounded per-item attempts / no retry / project-specific / none>`
- Multi-key consistency policy: `<independent keys / single aggregate key / generation pointer / transactional source of truth / none>`
- Direct `$KV.*` publishing allowed: `no`
- JetStream atomic batch publishing: `<disabled / separately verified advanced profile / none>`
- Production bucket administrative operations use `external-system-only`: `yes`
- Active NATS KV cache rule/skill: `<python_nats_kv_cache.md + python-nats-kv-cache / none>`
- If FastAPI is active, use FastAPI rule/skill for app wiring and API behavior: `<yes/no/not applicable>`
- If security-sensitive data or credentials are involved, use security skill: `<yes/no/not applicable>`
- Real JetStream integration-test boundary: `<Testcontainers / Docker Compose / project test server / none>`
- Test bucket isolation policy: `<unique run/test/xdist-worker buckets / project-specific / none>`

## Database Profile

Keep only when the project has a database.

This generic profile does not require a rule/skill pair. Select only existing materials for the active toolkit and database backend. When the project uses code/test subagents, select `database_architect` explicitly under Agent Roles if required; the generic database profile does not automatically enable specialist delegation. Current repository SQLAlchemy coverage is skills-only: `python-sqlalchemy-core` for backend-neutral SQLAlchemy behavior, `python-sqlalchemy-sqlite` for SQLite-specific behavior, and `python-sqlalchemy-mysql` for MySQL through `aiomysql`. Both database-specific skills require `python-sqlalchemy-core` as their base skill. For Java, `java_sql.md + java-sql` covers JDBC with specific PostgreSQL, MySQL and Microsoft SQL Server references. Select the corresponding Spring JDBC, Spring Data JPA or Ebean profile independently when applicable. Verify behavior against the actual engine and driver. No Java profile is implied for Python or Go. Skill activation follows the project's declared backend and dependency policy; a mechanism found in another backend's material can still be evaluated as a design candidate. Independently verify the target engine's supported syntax and guarantees, relevant driver/version, transaction and locking semantics, and integration tests before choosing it. Selection follows technical criteria rather than the originating skill's database label. Go database coverage is separately provided by the `go_gorm.md + go-gorm` base pair and an optional `go_gorm_sqlite_goose.md + go-gorm-sqlite-goose` overlay for SQLite + Goose v3. Do not activate Python database skills for Go.

- Database enabled: `<yes/no>`
- Database toolkit/ORM: `<SQLAlchemy / GORM / Prisma / Django ORM / JDBC / Spring JDBC / Spring Data JPA / Ebean / raw SQL / none / other>`
- Active database: `<SQLite / PostgreSQL / MySQL / Microsoft SQL Server / none / other>`
- Database server family: `<SQLite / MySQL / MariaDB / PostgreSQL / Microsoft SQL Server / project-specific / none>`
- Database server version: `<exact version / supported version constraint / project-specific / none>`
- Database product/edition/deployment evidence: `<server or managed-service variant and official version source / project-specific / none>`
- Database driver: `<aiosqlite / aiomysql / asyncpg / psycopg / psycopg2 / pg8000 / pyodbc / aioodbc / pymssql / mysqlclient / mattn/go-sqlite3 / modernc.org/sqlite / pgJDBC / Connector/J / Microsoft JDBC Driver / none / other>`
- Native client/ODBC driver version and security settings (when applicable): `<verified installation, TLS/certificate validation and driver version / project-specific / not applicable>`
- Database pool library: `<aiosqlitepool / SQLAlchemy pool / HikariCP / none / other>`
- Migration tool: `<Alembic / Goose v3 / raw SQL / Flyway / Liquibase / Prisma migrations / project-specific / none>`
- Migration policy: `<policy / none>`
- Active database toolkit skill: `<python-sqlalchemy-core / go-gorm / java-sql / spring-jdbc / spring-data-jpa / java-ebean / none / other>`
- Active database-specific skill: `<python-sqlalchemy-sqlite / python-sqlalchemy-mysql / go-gorm-sqlite-goose / none / other>`
- Transaction isolation, row versioning and query/table-hint policy: `<verified engine-specific configuration and allowed hints / project-specific / none>`
- Stored routine policy, if used: `<versioned definitions, call interface, permissions, transaction and error ownership / project-specific / none>`
- Dependency versions source: `<pyproject.toml / package.json / go.mod / project-specific / none>`

### SQLAlchemy MySQL Through aiomysql

Keep only when SQLAlchemy 2.x uses MySQL through the `aiomysql` async driver. This subsection activates `python-sqlalchemy-mysql` only when it is enabled, declares MySQL rather than MariaDB, and names the exact required skill pair.

- SQLAlchemy MySQL enabled: `<yes/no>`
- Declared server family: `<MySQL / none>`
- Declared MySQL version: `<exact major.minor.patch / supported major.minor constraint / none>`
- Runtime server verification: `<SELECT @@version, @@version_comment / deployment source / none>`
- SQLAlchemy version source: `<pyproject.toml / lockfile / project-specific / none>`
- `aiomysql` version source: `<pyproject.toml / lockfile / project-specific / none>`
- Python runtime compatibility evidence: `<upstream supported / project integration tests / none>`
- Connection settings source: `<settings provider / project-root .env / secret manager / none>`
- TLS verification source: `<settings provider / secret manager / project-specific / none>`
- Shared engine lifecycle owner: `<FastAPI lifespan / app resource manager / CLI / worker / project-specific / none>`
- Pool settings source: `<settings provider / project-specific / none>`
- Total pool connection budget: `<calculation across engines/workers/replicas + reserve / none>`
- Pool stale-connection policy: `<pool_pre_ping + pool_recycle / project-specific / none>`
- Pool checkout timeout source: `<settings field / project-specific / none>`
- Connect timeout source: `<settings field / project-specific / none>`
- InnoDB row-lock timeout policy: `<settings/runtime contract / project-specific / none>`
- Metadata-lock timeout policy: `<migration session setting / deployment timeout / project-specific / none>`
- Transaction isolation policy: `<READ COMMITTED / REPEATABLE READ / SERIALIZABLE / project-specific / none>`
- SQL mode policy: `<strict declared value / deployment source / runtime verification / project-specific / none>`
- Connection character set: `<utf8mb4 / project-specific / none>`
- Collation policy: `<schema/table/column policy / project-specific / none>`
- Transactional table engine: `<InnoDB / project-specific / none>`
- Deadlock and lock-timeout retry policy: `<bounded whole-unit-of-work retry / no automatic retry / project-specific / none>`
- Migration compatibility policy: `<expand-backfill-contract / project-specific / none>`
- Real MySQL integration-test boundary: `<Testcontainers / Docker Compose / project test server / none>`
- Test database isolation policy: `<unique run/xdist-worker database or schema / project-specific / none>`
- Active SQLAlchemy MySQL skills: `<python-sqlalchemy-core + python-sqlalchemy-mysql / none>`

## Persistence / Runtime Write Policy

Keep only when the project has persistence-specific runtime write constraints.

- Runtime write policy: `<single writer queue / direct sessions / unit of work / project-specific / none>`
- Read path policy: `<read sessions / read replicas / direct reads / project-specific / none>`
- Write path owner: `<writer loop / service unit-of-work / repository / project-specific / none>`
- Durability/backpressure policy: `<bounded queue / durable queue / reject on overload / project-specific / none>`
- Deployment process/worker assumption: `<single worker / multi-worker / project-specific / none>`

## HTTP Client Profile

For Java use the Java HTTP Client Profile independently of this Python section.

Keep only when outgoing Python HTTP calls use `HTTPX` together with the `httpx-retries` retry layer. This profile and `python-httpx-client` do not apply when another HTTP client library or retry layer is active; use a separate project-specific profile and skill for those combinations.

- HTTP client enabled: `<yes/no>`
- HTTP client library: `HTTPX`
- Retry layer: `httpx-retries`
- Timeout policy source: `<settings / AGENT_PROJECT.md / project-specific / none>`
- External dependency stub policy: `<MockTransport / RESPX / pytest-httpserver / provider sandbox / contract fake / none / project-specific>`
- Active HTTP client skill: `<python-httpx-client / none>`
- Dependency versions source: `<pyproject.toml / package.json / project-specific / none>`

## Security Profile

Keep only when the project has security-sensitive code.

- Security enabled: `<yes/no>`
- Authentication/authorization policy source: `<project code / docs / none / other>`
- Password hashing / key derivation library: `<argon2-cffi / bcrypt / passlib / none / other>`
- Secrets/configuration policy: `<environment / secret manager / settings provider / project-specific / none>`
- Active security skill: `<python-backend-security / java-security / spring-security / none / other>`
- Dependency versions source: `<pyproject.toml / package.json / project-specific / none>`

## Formatting And Linting Profile

For Java choose the formatter, EditorConfig scope and diagnostic providers in the Java Quality Profile.

Keep only when formatting or linting is active.

- Prettier enabled: `<yes/no>`
- Prettier config path: `<path / none>`
- Prettier ignore path: `<path / none>`
- Prettier check command: `<command / none>`
- Prettier write command: `<command / none>`
- Prettier plugin policy: `<no plugins / project-approved only / list>`
- Tailwind class sorting enabled through Prettier: `<yes/no/not applicable>`
- ESLint enabled: `<yes/no>`
- ESLint config path: `<path / none>`
- ESLint conflict handling with Prettier: `<eslint-config-prettier / project-specific / none>`
- Formatter scope policy: `<changed files only / targeted globs / full repository / project-specific>`

## TypeScript / JavaScript Profile

Keep only when TypeScript or JavaScript is active.

- TypeScript/JavaScript enabled: `<yes/no>`
- Runtime: `<Node.js / browser / Deno / Bun / none / other>`
- Package manager: `<npm / pnpm / yarn / none / other>`
- Framework: `<Node-RED / Vue / Fastify / Express / NestJS / none / other>`
- Build tool: `<Vite / Webpack / Rollup / tsc / none / other>`
- TypeScript config paths: `<tsconfig paths / none>`

## Node.js Service Profile

Keep only for non-browser Node.js services.

- Node.js service enabled: `<yes/no>`
- Service boundary: `<HTTP API / CLI / worker / queue consumer / scheduled job / mixed / none>`
- Runtime entrypoint: `<path / none>`
- Composition root: `<path / none>`
- Environment loading policy: `<.env / process env / project-specific / none>`
- Real dependency policy for tests: `<Testcontainers / Docker Compose / local services / none / project-specific>`
- Active Node.js service E2E rule: `<nodejs_service_e2e_testing.md / none>`
- Active Node.js service E2E skill: `<nodejs-service-e2e-testing / none>`

## TypeScript Fastify Profile

Keep only for TypeScript-authored Fastify 5.x HTTP applications on Node.js. JavaScript-only applications, other major versions and framework-owned adapters such as NestJS require separate project-specific materials. Do not migrate versions, language or module format merely to activate this profile.

The enabled specialized section names the exact Fastify pair and required TypeScript base pair. Select both pairs explicitly (or through the enabled section) and validate the full dependency closure; disabled, conflicting or missing required entries make activation invalid. A package mention alone is not activation. Node.js Service E2E and generic Jest profiles are independent optional overlays.

- Fastify enabled: `<yes/no>`
- Fastify major: `5.x`
- Fastify resolved version and plugin compatibility sources: `<package.json / lockfile / runtime / project-specific>`
- Node.js version and support evidence: `<engines + CI/runtime + LTS / project-specific>`
- Runtime authoring language: `TypeScript`
- Source extension: `<.ts / .mts / .cts per project>`
- Execution strategy: `<tsc / tsx / native type stripping / project-specific>`
- TypeScript configuration and version source: `<tsconfig paths + lockfile / project-specific>`
- Module format: `<ESM / CommonJS / project-specific>`
- Application composition root and server entrypoint: `<paths>`
- Plugin registration strategy: `<manual / autoload / mixed / project-specific>`
- Schema/validator/serializer strategy: `<JSON Schema / TypeBox / Zod / project-specific>`
- Type provider: `<provider and version source / none>`
- HTTP error and authorization policies: `<policy / not applicable for authorization only if justified>`
- OpenAPI and docs exposure/validation: `<policy / none>`
- Configuration and secret source policy: `<policy>`
- Logging, redaction and request ID policy: `<policy>`
- Proxy/trust and HTTP protocol policy: `<policy / no proxy>`
- Request limits, receive/handler/upstream deadlines: `<policy>`
- Startup/shutdown, cancellation and resource ownership: `<policy>`
- HTTP testing strategy: `<inject / real HTTP / mixed>`
- Test runner: `<node:test / Jest / Vitest / project-specific>`
- Type-check, test and applicable build/contract commands: `<commands / unavailable with reason>`
- Required TypeScript base rule/skill: `<typescript_core.md + typescript-core / none>`
- Active Fastify rule/skill: `<fastify.md + fastify-expert / none>`

## TypeScript Node-RED Contrib Profile

Keep only when `node-red-contrib` is active. This portable profile covers **TypeScript-authored** custom/contrib node modules that register runtime node types and editor definitions. JavaScript-only node modules, packaged subflows, and the separate Node-RED plugin API are outside this profile unless separate project-specific materials are added.

The specialized section activates the Node-RED contrib rule/skill pair only when it is enabled, activates the required `typescript_core.md + typescript-core` base pair, declares the TypeScript/declaration/runtime/build sources, and names the exact Node-RED pair. A project-owned postbuild/artifact implementation or explicit equivalent is also required; the target build must never execute the skill asset directly. Required fields depend on the selected artifact strategy: `sourceRoot` is required for canonical `editorHtml: copy` and may be not applicable for `validate-only`. A disabled section, a non-TypeScript runtime authoring language, a missing field required by the selected strategy, or an absent postbuild/equivalent makes the profile invalid.

- Node-RED contrib enabled: `<yes/no>`
- Runtime authoring language: `TypeScript`
- Runtime source extension: `.ts`
- Runtime artifact language: `JavaScript`
- Package name source: `<package.json / project-specific / none>`
- Supported Node-RED version constraint source: `<package.json node-red.version / project documentation / none>`
- Development/test Node-RED version source: `<package.json / lockfile / local runtime / CI / project-specific / none>`
- Node.js version source: `<package.json engines / CI / runtime / project-specific / none>`
- TypeScript version source: `<package.json / lockfile / project-specific / none>`
- TypeScript config paths: `<tsconfig paths / project-specific / none>`
- Node-RED runtime declaration source: `<@types/node-red / project declarations / other verified declaration source / none>`
- Node-RED declaration version source: `<package.json / lockfile / project-specific / none>`
- Emitted JavaScript module format: `<CommonJS / ESM / mixed / project-specific / none>`
- Runtime node entrypoint source: `package.json -> node-red.nodes`
- Runtime TypeScript source layout: `<paths / project-specific / none>`
- Runtime JavaScript build output: `<paths / project-specific / none>`
- Editor artifact layout: `<paths / project-specific / none>`
- Editor logic authoring strategy: `<inline editor JavaScript / TypeScript built into editor resources / mixed / project-specific / none>`
- Node-RED postbuild implementation: `<canonical project-owned copy / project-specific equivalent / none>`
- Project-owned postbuild implementation location: `<scripts/node-red-postbuild.mjs / task-runner config / build config / project-specific / none>`
- Canonical skill asset source: `.agents/skills/node-red-contrib-expert/scripts/node-red-postbuild.mjs`
- Postbuild configuration source: `<package.json node-red-build / project-specific / none>`
- Postbuild source root: `<path / not applicable for validate-only / project-specific / none>`
- Postbuild output root: `<path / project-specific / none>`
- Editor HTML strategy: `<copy / validate-only / project-specific / none>`
- Explicit postbuild copy mappings: `<list / none>`
- Postbuild integration: `<npm postbuild / explicit build chain / task runner / project-specific / none>`
- Clean-before-build policy: `<required / build tool guarantees clean output / project-specific / none>`
- Artifact check command: `<command / none>`
- Packed-package validation command: `<npm pack --dry-run / project-specific / none>`
- Runtime bundling policy: `<plain TypeScript compilation / project-specific bundler with compatibility evidence / none>`
- Config nodes enabled: `<yes/no>`
- Node credentials enabled: `<yes/no>`
- Custom HTTP surfaces: `<none / httpAdmin / httpNode / both / project-specific>`
- Editor resources path: `<resources/ / project-specific / none>`
- Required TypeScript base rule/skill: `<typescript_core.md + typescript-core / none>`
- Active Node-RED contrib rule/skill: `<node_red_contrib.md + node-red-contrib-expert / none>`
- Optional active overlays: `<node-red-contrib-testing / typescript-jest-testing / eslint-typescript / prettier-formatting / ui-ux-validation / playwright-ui-validation-mcp / nodejs-service-e2e-testing / none>`

## Vue 3 + TypeScript + Vite Profile

Keep only when `vue3-typescript-vite` is active. This profile and the `vue3_typescript_vite.md + vue3-typescript-vite-expert` pair do not apply to Vue 2, JavaScript-only Vue projects, or Vue projects using a build tool other than Vite; use a separate project-specific profile, rule, and skill for those stacks.

- Vue frontend enabled: `<yes/no>`
- Vue version: `3.x`
- TypeScript in Vue SFCs: `yes`
- Build tool: `Vite`
- SFC style policy: `<plain CSS / SCSS / CSS Modules / Tailwind utilities / mixed / project-specific>`
- Vue Router enabled: `<yes/no>`
- Pinia enabled: `<yes/no>`
- VueUse enabled: `<yes/no>`

## Vue SVG Graphics Profile

Keep only when `vue-svg-graphics` is active. This profile is an overlay for reusable SVG graphics rendered by Vue 3 and requires the active `vue3-typescript-vite` profile together with the exact `vue_svg_graphics.md + vue-svg-graphics-expert` pair. Static SVG assets that do not need Vue-rendered geometry, paint, semantics, or motion do not require this profile.

- Vue SVG graphics enabled: `<yes/no>`
- SVG usage: `<icons / illustrations / backgrounds / charts / diagrams / interactive graphics / mixed / none>`
- Primary rendering mode: `<inline Vue SFC / Vite-managed asset / symbol sprite / data-driven SVG / mixed / none>`
- Browser targets: `<exact Chrome/Edge/Firefox/Safari/iOS targets / browserslist source / project-specific / none>`
- SSR enabled: `<yes/no>`
- SVG ID strategy: `<Vue useId / explicit idPrefix / deterministic project allocator / none>`
- Geometry source: `<static presets / typed props / external data / geometry helpers or composables / mixed / none>`
- Coordinate-system policy: `<stable viewBox + preserveAspectRatio policy / data coordinates / project-specific / none>`
- Responsive composition policy: `<safe central crop / named landscape and portrait presets / edge-aligned focal point / project-specific / none>`
- Color token source: `<CSS custom properties / Tailwind v4 @theme / design system / currentColor / mixed / none>`
- Accessibility classification policy: `<decorative/informative/functional/complex required / project-specific / none>`
- Animation mechanisms: `<none / CSS transitions / CSS keyframes / Web Animations API / SMIL / controlled script / mixed>`
- Reduced-motion policy: `<required / project-specific / none>`
- SVG optimization policy: `<reviewed SVGO config / manual / project-specific / none>`
- Visual validation matrix: `<Chromium / Firefox / WebKit / exact-version browser farm / manual target browsers / project-specific / none>`
- Active Vue SVG rule/skill: `<vue_svg_graphics.md + vue-svg-graphics-expert / none>`
- Optional active styling/motion overlays: `<css / css-animation / tailwind-css / scss / none>`
- Optional active UI/testing overlays: `<ui-ux-validation / playwright-ui-validation-mcp / vitest-vue-testing / vue-playwright-e2e-testing / none>`

## Styling Profile

Keep only styling subsections used by the project.

### Plain CSS

- CSS enabled: `<yes/no>`
- CSS entry points: `<paths / none>`
- CSS Modules enabled: `<yes/no>`
- Browser support policy: `<policy / browserslist / project-specific>`
- Active CSS rule/skill: `<css.md + css-expert / none>`

### CSS Animation / Motion

- CSS animation/motion enabled: `<yes/no>`
- Motion token source: `<CSS custom properties / design system / none / project-specific>`
- Reduced-motion policy: `<required / project-specific / none>`
- Active CSS animation rule/skill: `<css_animation.md + css-animation-expert / none>`

### Tailwind CSS

- Tailwind enabled: `<yes/no>`
- Tailwind version/integration: `<v4 / v3 / project-specific / none>`
- Tailwind stylesheet entry point: `<path / none>`
- Tailwind and SCSS coexistence policy: `<v4 separate plain CSS entry point / existing v3 build pipeline / project-specific / not applicable>`
- Tailwind class sorting enabled through Prettier: `<yes/no>`
- Active Tailwind rule/skill: `<tailwind_css.md + tailwind-expert / none>`

### SCSS

- SCSS enabled: `<yes/no>`
- Sass implementation: `<Dart Sass / project-specific / none>`
- SCSS entry points: `<paths / none>`
- Shared SCSS module policy: `<@use/@forward / legacy @import allowed / project-specific>`
- Active SCSS rule/skill: `<scss_styling.md + scss-expert / none>`

## UI / Browser Validation Profile

Keep only when UI/UX validation or Playwright MCP validation is active. The ui_ux_validation.md + ui-ux-review pair has an intentional mutual hard dependency; both must be independently active with material_dependencies.md available. General UI/UX validation applies to the actual surface; browser routes, dev server and Playwright fields are web-only. Native Android evidence is declared in its applicable Android UI/UX and testing profiles or project-specific validation policy.

- UI/UX validation enabled: `<yes/no>`
- Active UI/UX rule/skill: `<ui_ux_validation.md + ui-ux-review / none>`
- UI/UX surfaces and non-browser validation evidence: `<web / native / mixed; applicable device/window, inputs, accessibility and project commands>`
- Playwright MCP validation enabled: `<yes/no>`
- Playwright MCP server name: `<name / none>`
- Dev server URL source: `<AGENT_PROJECT.md / env / project-specific / none>`
- Target routes for UI validation: `<routes / project-specific / none>`
- Screenshot/artifact path: `<path / none>`

## Testing Profiles

Keep only testing subsections used by the project. For Java use the Java Testing, Spring Boot Testing and Java Service E2E Testing profiles above as applicable.

### Python Service E2E Testing

- Python service E2E enabled: `<yes/no>`
- E2E boundary: `<HTTP API / CLI / worker / queue consumer / scheduled job / filesystem flow / database-backed flow / mixed>`
- E2E command: `<command / none>`
- App/process start policy: `<subprocess / project entrypoint / Docker Compose / Testcontainers / in-process app boundary / project-specific / none>`
- Dependency setup: `<Testcontainers / Docker Compose / project-specific / none>`
- External dependency stub policy: `<pytest-httpserver / RESPX / provider sandbox / contract fake / none / project-specific>`
- Data isolation policy: `<unique DB/schema/queue/bucket/temp-dir/test IDs / project-specific>`
- Parallel E2E policy: `<serial / xdist-safe / project-specific>`
- Active Python service E2E rule/skill: `<python_service_e2e_testing.md + python-service-e2e-testing / none>`

### Framework-neutral TypeScript Jest Testing

Keep only when framework-neutral TypeScript unit or integration testing through Jest is active. Frontend framework tests use their stack-specific testing profiles.

- TypeScript Jest testing enabled: `<yes/no>`
- Test runner: `Jest`
- Jest configuration source: `<jest.config.* / package.json / project-specific / none>`
- TypeScript transformer: `<ts-jest / Babel / SWC / project-specific / none>`
- Test environment: `<node / jsdom / project-specific / none>`
- Unit test command: `<command / none>`
- Integration test command: `<command / none>`
- Active test rule/skill: `<typescript_jest_testing.md + typescript-jest-testing / none>`

### TypeScript Node-RED Contrib Runtime / Component Testing

Keep only when `node-red-contrib-testing` is active. This testing overlay requires the active TypeScript `node-red-contrib` profile and exact base/testing rule/skill pairs. Runner configuration, generic TypeScript tests, browser editor tests, and separate-process E2E remain independent overlays.

- Node-RED contrib testing enabled: `<yes/no>`
- Node-RED runtime/component test source language: `TypeScript`
- Test source extension: `.ts`
- Node-RED test helper: `<node-red-node-test-helper / project-specific / none>`
- Test helper version source: `<package.json / lockfile / project-specific / none>`
- Node-RED test-helper declaration source: `<@types/node-red-node-test-helper / project declarations / other verified declaration source / none>`
- Test-helper declaration version source: `<package.json / lockfile / project-specific / none>`
- Test TypeScript config source: `<tsconfig path / runner config / project-specific / none>`
- Test runtime Node-RED version source: `<package.json / lockfile / helper.init runtime / CI / project-specific / none>`
- Test runner: `<Jest / Vitest / Mocha / project-specific / none>`
- Node-RED runtime/component test command: `<command / none>`
- Test-flow fixture policy: `<minimal typed inline flows / dedicated typed fixtures / mixed / project-specific / none>`
- Credentials fixture policy: `<helper credentials argument with synthetic typed values / project-specific / none>`
- Helper HTTP server policy: `<only route suites / project-specific / none>`
- Runtime cleanup policy: `<helper.unload + stop server when started / project-specific / none>`
- Active base Node-RED rule/skill: `<node_red_contrib.md + node-red-contrib-expert / none>`
- Active Node-RED testing rule/skill: `<node_red_contrib_testing.md + node-red-contrib-testing / none>`
- Optional runner/browser/E2E overlays: `<typescript-jest-testing / ui-ux-validation / playwright-ui-validation-mcp / nodejs-service-e2e-testing / none>`

### Vue Unit / Component Testing

- Vue component testing enabled: `<yes/no>`
- Test runner: `<Vitest / project-specific / none>`
- Vue Test Utils enabled: `<yes/no>`
- Active Vue testing rule/skill: `<vitest_vue_testing.md + vitest-vue-testing / none>`
- Router testing overlay: `<vue_router_testing.md + vue-router-testing / none>`
- Pinia testing overlay: `<pinia_testing.md + pinia-testing / none>`
- VueUse testing overlay: `<vueuse_testing.md + vueuse-testing / none>`

### Vue Playwright E2E Testing

- Vue Playwright E2E enabled: `<yes/no>`
- Playwright config path: `<path / none>`
- E2E command: `<command / none>`
- App start/preview command: `<command / none>`
- Base URL source: `<config/env/project-specific / none>`
- Browser matrix: `<chromium/firefox/webkit/project-specific>`
- Active Vue Playwright E2E rule/skill: `<vue_playwright_e2e_testing.md + vue-playwright-e2e-testing / none>`

### Node.js Service E2E Testing

- Node.js service E2E enabled: `<yes/no>`
- E2E boundary: `<HTTP API / CLI / worker / queue / database-backed flow / filesystem flow / mixed>`
- E2E command: `<command / none>`
- Dependency setup: `<Testcontainers / Docker Compose / project-specific / none>`
- Active Node.js service E2E rule/skill: `<nodejs_service_e2e_testing.md + nodejs-service-e2e-testing / none>`

## External Systems Profile

Keep only external-system subsections used by the project.

### Jira Data Center 8.22.x

Keep only when `jira-data-center` is active. This profile and the `jira_data_center.md + jira-data-center` pair support Jira Data Center / Jira Software `8.22.x` only. Another Jira major/minor version requires separate verified profile materials; do not change the version field to claim compatibility.

The specialized section activates the Jira rule/skill pair only when it is enabled, declares a supported version, and names the exact pair. Missing values, `none`, a disabled section, or any version outside `8.22.x` make the Jira profile invalid.

- Jira Data Center enabled: `<yes/no>`
- Jira product: `<Jira Data Center / Jira Software / both / project-specific / none>`
- Declared Jira version: `<8.22.x / exact 8.22.z / none>`
- Runtime version verification: `GET /rest/api/2/serverInfo`
- Jira instance/environment: `<instance name + prod/stage/dev/test / none>`
- Jira base URL source: `<JIRA_BASE_URL in project-root .env / settings provider / secret manager / none>`
- Authentication method: `<PAT bearer / OAuth 1.0a / Basic Auth over HTTPS / cookie / none>`
- Credential source: `<JIRA_PAT in project-root .env / settings provider / secret manager / none>`
- Timeout source: `<JIRA_TIMEOUT_SECONDS in project-root .env / settings provider / project-specific / none>`
- TLS verification source: `<JIRA_VERIFY_TLS in project-root .env / settings provider / project-specific / none>`
- Platform API root: `/rest/api/2`
- Jira Software Agile API: `</rest/agile/1.0 enabled / disabled / not applicable>`
- Active Jira rule/skill: `<jira_data_center.md + jira-data-center / none>`
- External-system request gate required: `yes`

### Obsidian MCP Core

Keep whenever any Obsidian profile is active. The wiki and taskbook profiles require this core profile but do not activate each other.

- Obsidian MCP core enabled: `<yes/no>`
- Semantic Notes Vault MCP server name: `<name / none>`
- Obsidian project logical root: `<MCP-configured logical root / none>`
- Active core skill: `<obsidian-mcp-core / none>`
- Physical vault filesystem access policy: `MCP-only; no shell/editor/script/Git access`
- Obsidian Templater enabled: `<yes/no>`
- Templater policy: `<templates through MCP / no executable template changes without approval / project-specific / none>`
- PUML Viewer enabled: `<yes/no>`

### Obsidian LLM Wiki

Keep only when `obsidian-llm-wiki` is active. Requires `obsidian-mcp-core`.

- Obsidian LLM Wiki enabled: `<yes/no>`
- Active wiki rule/skill: `<obsidian_llm_wiki.md + obsidian-llm-wiki / none>`
- Raw sources logical path: `<raw/ / project-specific / none>`
- Wiki logical path: `<wiki/ / project-specific / none>`
- Archive logical path: `<archive/ / project-specific / none>`
- Wiki index path: `<wiki/index.md / project-specific / none>`
- Source register path: `<wiki/Source Notes.md / project-specific / none>`
- Wiki log path: `<wiki/log.md / project-specific / none>`
- Local context fallback outbox: `<path / none>`

### Obsidian Taskbook

Keep only when `obsidian-taskbook` is active. Requires `obsidian-mcp-core`; does not require `obsidian-llm-wiki`.

- Obsidian taskbook enabled: `<yes/no>`
- Active taskbook rule/skill: `<obsidian_taskbook.md + obsidian-taskbook / none>`
- Task root logical path: `<tasks/{project_key} / project-specific / none>`
- Project task overview path: `<tasks/all-tasks-{project_key} / project-specific / none>`
- Workspace task overview path: `<all-tasks-workflow / project-specific / none>`
- Task archive logical path: `<tasks/archive/{project_key} / project-specific / none>`
- Local task fallback outbox: `<path / none>`
- Request-routing side-effect gate required: `yes`

## Dependency Policy

- Existing dependency source of truth: `<pyproject.toml / package.json / go.mod / pom.xml / Gradle settings, build logic, version catalogs, platforms and locks / project-specific / none>`
- New dependencies require explicit user approval: `<yes/no>`
- Runtime dependencies policy: `<policy>`
- Development dependencies policy: `<policy>`
- Security-sensitive dependencies policy: `<policy>`

## Project Description

- Primary project documentation: `<README.md / docs path / none>`
- Architecture documentation: `<docs path / Obsidian logical path / none>`
- Important project notes: `<freeform / none>`

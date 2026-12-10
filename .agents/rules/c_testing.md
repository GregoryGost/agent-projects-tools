# C Testing rules

Activate only via exact c_testing.md Active Rules entry, c-testing Active Stack Profiles entry, or enabled C Testing Profile naming the exact rule/skill pair. Merely mentioning C or having tools installed does not activate materials.

## Required skills

- c-testing
- c-core

Required rule: .agents/rules/c_core.md (must be independently active).

## Engineering constraints

- Use independent requirement-based oracles, real selected runner/target and safe test fixtures. Check relevant boundary, failure, allocation, partial init, cleanup and ABI paths. Do not pass contractually invalid UB inputs as ordinary acceptance cases.
- Use deterministic coordination and approved scoped failure injection; no arbitrary sleeps, new frameworks, dependencies or production features solely for testing.
- Verify sanitizer compatibility and actual tool/platform coverage; use bounded local fuzzing only when authorized. Distinguish reports, startup failures, assertion failures and actual execution counts. Coverage is project-defined, not proof of correctness.
- Apply c-concurrency only if independently active; no hard dependency from synchronous tests. Release owned resources and report final snapshot, command, oracle, result and missing mandatory gates NOT VERIFIED.

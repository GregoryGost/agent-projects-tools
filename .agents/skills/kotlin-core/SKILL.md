---
name: kotlin-core
description: "Use for idiomatic Kotlin, type and null safety, API and architecture design, JVM interoperability, resource ownership, compiler/IDE diagnostics and expert review."
---

# Kotlin Core — language-level engineering

Platform-neutral Kotlin guidance. JVM, Android, Native, JS and Wasm are different targets; use only the verified project target. Coroutine, Flow and test-specific guidance belongs to independently active overlays.

## Activation and investigation

1. Read AGENTS.md, CODEX_PROJECT.md and the actual source, callers, tests, manifests, build/CI settings and relevant source sets. Apply kotlin_core.md only when independently active; this skill alone does not activate the rule or other materials.
2. Establish compiler, languageVersion, apiVersion, stdlib, target and effective compilation settings; for JVM distinguish tool JDK, runtime JDK and bytecode target. Resolve actual dependency versions and opt-in requirements, not latest web examples.
3. Reconstruct invariants, absence/error semantics, API compatibility, mutability, dependency direction, resource owners, cleanup and concurrent access. Compare the smallest adequate design with alternatives.
4. Load focused references below; verify disputed or version-sensitive claims using official sources and the selected version.
5. Use authorized project commands and selected diagnostics on the final saved snapshot. Report exact scope/configuration and distinguish pre-existing, new, stale and unavailable findings. No unapproved installs, upgrades, broad format, blanket suppressions or invented acceptance gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Idioms, naming, formatting, functions, KDoc | references/idiomatic-kotlin.md |
| Nullability, casts, initialization | references/type-system-and-null-safety.md |
| Data, identity, sealed types, immutable state | references/object-model-and-state.md |
| Boundaries, dependency direction, compatibility | references/architecture-and-api-design.md |
| Exceptions, validation, typed outcomes | references/errors-and-contracts.md |
| Collections, generics, lazy pipelines | references/collections-and-generics.md |
| Resource ownership, close, cleanup | references/resource-ownership-and-lifecycle.md |
| Java/JVM boundary contracts | references/java-interoperability.md |
| Versions, source sets, compilation | references/toolchain-and-build.md |
| Compiler, editor and static analysis | references/static-analysis-and-diagnostics.md |
| Evidence-led performance, memory retention | references/performance-and-memory.md |
| Review and handoff | references/review-checklist.md |
| Primary documentation and version caveats | references/official-sources.md |

## Engineering defaults

- Prefer val, read-only views with appropriate ownership, narrow visibility, natural expressions, explicit contracts and composition. Neither val nor List proves deep immutability.
- Represent meaningful absence and invalid state in types; do not mask missing required data with !!, unsafe casts or invented defaults. Validate external boundaries, including Java platform types.
- Use data/sealed/value classes and interfaces when their actual semantics help; do not introduce layers, DI frameworks or repositories by default.
- Identify owned versus borrowed resources and guarantee appropriate cleanup on success/failure; GC is not resource shutdown. Use active coroutine materials for suspend-specific cleanup and cancellation when selected.
- Prefer project conventions; Kotlin Coding Conventions fill gaps. If the code-comment-quality rule/skill pair is independently active, document every authored affected function/method (including short/local/private functions), field/property, constant and variable/local/loop binding as required by that pair. Use KDoc where appropriate and explicit nearby or named group comments for local bindings. Do not copy generic wording into code.
- Classify review evidence as CORRECTNESS, COMPATIBILITY, CONCURRENCY, RESOURCE, DESIGN, PERFORMANCE or STYLE; give location, contract, consequence, smallest correction, validation and uncertainty. Respect request routing and handoff ownership.

For actual Kotlin Android work, the independently active android-core pair owns platform components, lifecycle, persistence and API behavior. android-gradle owns selected Android build integration, android-compose owns Compose. None is a reverse hard dependency of Kotlin core.

---
name: kotlin-testing
description: "Use for Kotlin behavioral tests, kotlin.test and selected runners, coroutine virtual time and Flow tests when active, resource isolation, concurrency regressions and coverage."
---

# Kotlin Testing — behavioral evidence

## Required Dependencies

- kotlin-core
- .agents/rules/kotlin_core.md

Apply kotlin_testing.md only when independently active. This skill supports synchronous Kotlin without kotlinx.coroutines. Async and Flow-specific testing guidance must be coordinated with their independently active, dependency-valid materials; do not silently activate them or add libraries.

## Workflow

1. Read original requirements, approved architecture if applicable, full affected implementation/callers, existing tests, source sets, test runner/framework/version, build configuration, CI and declared commands.
2. Derive independent oracles for actual contracts, including negative paths and state/resource/cancellation risks where relevant. Select narrowest useful real boundary (unit, integration, concurrency, platform, E2E); no invented requirement or private implementation assertion.
3. Use selected framework/runner and fixture ownership. For coroutine work with active kotlin-coroutines, use compatible selected kotlinx-coroutines-test or equivalent project mechanism; for Flow tests also apply active kotlin-flow. Choose scheduler/dispatcher, subscription readiness, bounded collection and cleanup by actual contract.
4. Execute focused and required broader checks only within authorization and existing architecture/DBA/ownership gates. Preserve initial failure; distinguish assertion failure, environment blocker, flaky/unverified and PASS. Real parallel checks supplement virtual-time tests where actual races matter.
5. Report oracle, commands, target/source set/variant, versions, snapshot, fixtures, result, cleanup and unmet checks. No implicit dependency installation, coverage threshold, baseline changes or fabricated acceptance.

## References

| Task | Reference |
| --- | --- |
| Runner, unit/integration boundaries and assertions | references/test-frameworks-and-boundaries.md |
| Virtual time, scheduler and dispatchers (coroutines active) | references/coroutine-testing.md |
| Stream/state/event oracles (Flow active) | references/flow-and-state-testing.md |
| Race, cancellation, timeout, lifecycle | references/concurrency-and-lifecycle-testing.md |
| Fixtures, resources and cleanup | references/fixtures-and-resource-isolation.md |
| Primary sources and tool versions | references/official-sources.md |

Do not load unrelated references for small synchronous tests. Respect project-selected coverage and diagnostics, not another language's defaults. Testing tools do not grant permission to mutate production, attach debuggers or start external systems.

When independently active, android-testing owns Android source-set/runner, instrumentation, emulators, device selection, ADB, Logcat and runtime evidence. Host Kotlin/JVM tests cannot replace required Android runtime tests. Use Android-specific materials only when independently selected.

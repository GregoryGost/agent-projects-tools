# Kotlin testing rules

Activate only via exact kotlin_testing.md Active Rules entry, kotlin-testing Active Stack Profiles entry, or enabled Kotlin Testing Profile naming the exact pair.

## Required skills

- kotlin-testing
- kotlin-core

Required rule: .agents/rules/kotlin_core.md (must be independently active).

## Testing constraints

- Derive independent oracles from original requirements and verified contracts; use approved architecture for risk-specific scenarios without overriding user requirements. Use actual selected runner, versions, source sets and build variants.
- Test relevant negative paths, state/ownership, cancellation, timeout, concurrent behavior and resource cleanup where contractual. Use deterministic coordination and real concurrency checks where appropriate; no arbitrary sleeps, invented requirements or incidental implementation assertions.
- For synchronous tests no coroutine dependency is required. Coroutine/Flow-specific guidance requires the corresponding independently active, dependency-valid overlays and compatible project-selected test tools; no implicit activation, installs or additional libraries.
- For virtual time, coordinate scheduler/dispatchers, establish subscription readiness, bound hot collectors and restore changed global test state. Virtual time does not establish multithreaded safety.
- Isolate fixtures and release owned resources on every relevant exit path, respecting actual authorization and borrowed resources. Use only declared commands within request-routing, architecture/DBA and test ownership gates.
- Verify discovery and actual execution on final snapshot. Report oracle, command, target/config, results, cleanup and missing required gates (NOT VERIFIED); no fabricated coverage target, blanket suppression or acceptance from debug observations.

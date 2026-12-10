# Kotlin Flow rules

Activate only via exact kotlin_flow.md Active Rules entry, kotlin-flow Active Stack Profiles entry, or enabled Kotlin Flow Profile naming the exact pair. Verify actual kotlinx.coroutines version/platform.

## Required skills

- kotlin-flow
- kotlin-coroutines

Required rule: .agents/rules/kotlin_coroutines.md (must be independently active). Validate its transitive core dependencies.

## Engineering constraints

- Select primitive by verified state/event/transfer, delivery, ordering, failure and lifecycle contract. Do not assume every Flow is cold or SharedFlow/Channel guarantees processing or durability.
- Preserve explicit mutable state ownership and stable snapshots; use atomic read-modify-write where concurrent updates can occur. StateFlow equality conflation, skipped intermediates and repeatable update lambdas must not break invariants or duplicate side effects.
- Verify replay, absence/slow subscribers, capacity, overflow, cancellation, exception transparency and operator context. Do not silently drop required effects, retry unsafe operations or assume collector cancellation rolls back effects.
- Establish sharing scope, start/stop/replay policy, upstream restarts and error handling; release callback registrations/resources on all required exit paths.
- Avoid unbounded buffers or detached sharing/collection without justified ownership and bounds. Do not impose event buses, UI architecture, Android APIs or additional dependencies.
- Use relevant references and independently active testing overlay; verify actual project commands and final snapshot. Report required unavailable gates as NOT VERIFIED. Respect request routing, architecture and ownership.

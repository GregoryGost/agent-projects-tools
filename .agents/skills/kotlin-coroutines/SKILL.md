---
name: kotlin-coroutines
description: "Use for kotlinx.coroutines, structured concurrency, Job and scope ownership, suspend functions, dispatchers, cancellation, supervision, channels, synchronization and async resource cleanup."
---

# Kotlin Coroutines — structured asynchronous engineering

## Required Dependencies

- kotlin-core
- .agents/rules/kotlin_core.md

Apply kotlin_coroutines.md only when independently active. Validate the complete material closure; kotlinx.coroutines is a separate runtime/library requirement, not an activation signal.

## Workflow

1. Read the actual caller/suspend/callback contracts, state/resource ownership, selected target and resolved kotlinx.coroutines version. Check platform/API/opt-in support and the real blocking behavior of dependencies.
2. Identify the lifetime owner, parent Job, launch boundary, result consumer, dispatcher, failure propagation, cancellation/timeout paths and any shared mutable state. Distinguish operation-scoped work from component-owned background work.
3. Choose the simplest sufficient primitive; prefer suspending sequential code unless concurrency is needed. Trace success, partial failure, cancellation before/during/after acquisition, completion and shutdown.
4. Use only relevant references. Preserve actual user requirements, do not introduce concurrency, global scopes, queues, retry infrastructure or diagnostics just because this material is active.
5. Apply authorized project validation on final snapshot; use active kotlin-testing for test-specific methods when selected. Report missing checks and limitations.

## Reference routing

| Task | Reference |
| --- | --- |
| Parent/child trees, sequential vs parallel | references/structured-concurrency.md |
| Long-lived owners, scope, Job and shutdown | references/scopes-and-job-lifecycle.md |
| Context, CPU/IO, blocking and interruption | references/dispatchers-and-blocking-io.md |
| Cooperative cancellation, timeout, suspend cleanup | references/cancellation-and-timeouts.md |
| Exceptions, async results, supervision | references/exceptions-and-supervision.md |
| Races, atomics, mutex and confinement | references/shared-state-and-synchronization.md |
| Channels, queues and bounds | references/channels-and-concurrency-limits.md |
| Callback bridges, resource handoff races | references/callback-interop-and-resource-cleanup.md |
| Runtime diagnosis | references/coroutine-debugging.md |
| Review | references/review-checklist.md |
| Official versioned API | references/official-sources.md |

## Defaults and handoff

- Preserve parent Job and cancellation; no detached work or swallowed cancellation. Explicit long-lived scopes have an owner and shutdown protocol. Supervision is deliberate failure isolation, not suppression.
- A suspend function can block. Select dispatcher/interruptibility by actual platform and API, not name; bound work where needed.
- Protect composite invariants and queue capacity. Verify cancelled, failed and successful paths release owned resources; distinguish request to cancel from confirmed termination.
- Flow/StateFlow specifics belong to independently active kotlin-flow. Android lifecycle scopes and Main availability are platform-specific.
- Report source, lifetime/cancellation/failure evidence, minimal correction, checks and uncertainty. Preserve request routing, architecture/DBA gates and test/process ownership.

When independently active, android-core owns Android lifecycle scope selection and repeatOnLifecycle, android-compose owns composition effects and lifecycle-aware UI collection, and android-vpn owns VPN session/worker termination. Preserve coroutine cancellation contracts; no Android runtime or overlay is implied by Kotlin coroutine activation.

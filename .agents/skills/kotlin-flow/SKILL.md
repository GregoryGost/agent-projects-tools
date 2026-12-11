---
name: kotlin-flow
description: "Use for kotlinx.coroutines Flow, StateFlow, SharedFlow, state modeling, stream operators, sharing, backpressure, event delivery and subscription lifecycle."
---

# Kotlin Flow — streams and observable state

## Required Dependencies

- kotlin-coroutines
- .agents/rules/kotlin_coroutines.md

The transitive Kotlin core rule/skill pair must also be active. Apply kotlin_flow.md only when independently active.

## Workflow

1. Read source, collectors, state owner, existing API/behavior/tests and actual kotlinx.coroutines version/platform. Identify cold vs hot source, producer scope, consumer lifetime and source-of-truth.
2. Establish contract: latest state vs each event vs competing consumption, initial value, ordering, replay, loss tolerance, buffer and overflow, failure, completion, cancellation and reconnection.
3. Choose simplest sufficient type/operators and trace each relevant subscription lifecycle, concurrent update and failure/cleanup path. Do not equate Flow interface with coldness or hot streams with reliable delivery.
4. Verify operators, sharing semantics, API/opt-ins and actual upstream/collector context. Use focused references. Apply independently active kotlin-testing for stream tests.
5. Check project-declared validation on final snapshot. Report explicit limitations, and preserve request routing and agent/ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Cold/hot model and primitive selection | references/cold-and-hot-flows.md |
| Operator semantics, context and errors | references/flow-operators-and-context.md |
| StateFlow, equality and atomic updates | references/stateflow-and-state-management.md |
| SharedFlow, replay and event semantics | references/sharedflow-and-event-delivery.md |
| stateIn/shareIn, sharing and subscriber lifecycle | references/sharing-and-subscription-lifecycle.md |
| callbackFlow/channelFlow, buffering and cleanup | references/callback-flow-and-backpressure.md |
| Critical review | references/review-checklist.md |
| Official versioned API | references/official-sources.md |

## Defaults

- Keep mutation under an explicit owner, expose read-only contracts, publish stable snapshots, and use atomic update when concurrent read-modify-write is possible. StateFlow conflation is not an event log.
- Treat loss, replay, cancellation of processing, ordering, buffer capacity and terminal behavior as contract decisions. No generic event bus, retry, caching or architecture pattern by default.
- Bind sharing/collection/callbacks to actual owners, stop resources when the contract requires, handle failures deliberately. Android Lifecycle/Compose collection is a separate platform concern, not a generic requirement.
- No implicit dependency changes, blanket opt-in or unreliable acceptance claims. Report evidence, smallest correction, final validation and uncertainties.

When independently active, android-core owns ViewModel/lifecycle state, repeatOnLifecycle and restoration; android-compose owns collectAsStateWithLifecycle and composition lifetime. Keep Flow delivery and sharing contracts here; lifecycle collection does not turn a hot stream into durable storage.

# Flow review checklist

Inspect producer, complete pipeline, collectors, actual source type, version and ownership. Trace real contracts rather than flagging every hot flow or buffer.
- Primitive: one result, cold computation, shared broadcast, observable state or competing work; documented delivery/ordering/completion.
- State: initial value, hidden mutation, stable equality, aliases, atomic concurrent update and pure transform.
- Operators: concurrency, context, exception transparency, retries, loss/rollback implications.
- Sharing: owner, start/stop, replay expiry, upstream restarts, errors and collector lifetime.
- Events: absent/slow/late subscribers, overflow, replay and explicit handling of send/emit result.
- Resources: registration/unregistration, late callbacks, cancellation and retained state, bounds.
- Tests: correct oracle for conflation and hot completion, scheduling and bounded collection, real concurrency when required.

Give source/line, consequence, concrete contract, smallest justified fix and validation/uncertainty. Do not change semantics to match the implementation or prescribe Android APIs generically. Sources: official-sources.md and selected references.

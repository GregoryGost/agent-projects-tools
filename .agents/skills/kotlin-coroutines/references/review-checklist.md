# Coroutine review checklist

Inspect full relevant definitions, callers, actual library contracts and project target/version. Evaluate only reachable risks.
- Parentage: operation vs component lifetime, no accidental Job replacement, owner cancellation and restart.
- Failure: launch/async observation, supervisor semantics, no broad swallowing or hidden retry.
- Dispatch: blocking vs nonblocking, actual platform dispatcher, interruptibility, thread affinity.
- Cancellation: cooperative loops, local timeout ownership, races and bounded essential cleanup.
- Concurrency: consistent invariant protocol, non-reentrant locks, in-flight bounds, lost updates.
- Transfer: channels, callback single completion, registration and undelivered resource cleanup.
- Termination: cancel vs join, partial acquisition, safe order, owned vs borrowed scope/dispatcher/handles.
- Validation: project-selected tools, deterministic tests and real parallel tests where justified. Missing required checks are NOT VERIFIED.

Record source/line, verified reachable failure, expected contract, smallest fix, checked final snapshot and limitations; do not broaden product behavior or start unauthorized tools. See official-sources.md and selected references.

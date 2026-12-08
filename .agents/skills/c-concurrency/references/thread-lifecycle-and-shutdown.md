# Thread lifecycle and shutdown

- Record which module creates/owns each worker, its context storage, start success/failure, join/detach policy, shutdown signal and completion guarantee. Detach is not stop and does not guarantee resource reclamation of reachable application state.
- Publish initialized state before starting access, handle partial startup failure by stopping/joining only successfully created owned threads, release synchronization primitives only when no worker/waiter can use them.
- Prefer cooperative stop with synchronized predicate and wakeup of blocked workers when consistent with the API. Avoid asynchronous cancellation/forced termination unless the established platform contract and cleanup guarantees demand it; POSIX cancellation points/cleanup differ from ISO C/Win32.
- Define who joins, self-join prevention, deadlines and whether drain or discard is allowed by real requirements. Never free callback context, queue or shared state before outstanding accesses end; do not claim a timeout proves termination.
- Use thread-local key/value destructors according to chosen API and verify ownership across worker exit. Do not leak or double-release on startup failures, repeated shutdown or interrupted waits.
- For tests/debugging, AGENTS.md governs owned temporary processes and independent gates. Release and verify owned resources; report incomplete shutdown, do not stop borrowed threads/processes.

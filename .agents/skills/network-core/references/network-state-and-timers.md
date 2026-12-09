# Network timers and resource state

Use monotonic elapsed time for deadlines where supported; separate idle, retry, protocol lifetime and session generation. Stop timers and reject stale callbacks after shutdown. Bound retries, pending operations, queues, connections and reassembly using project-specific budgets; do not invent a route-count limit. Avoid per-packet external control calls and unbounded goroutine/thread creation. A stop request is not completion; observe termination, cleanup and absence of stale side effects.

Use the actual project contract and version-matched [primary sources](official-sources.md).

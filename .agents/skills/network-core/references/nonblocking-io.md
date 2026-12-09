# Readiness, deadlines and partial I/O

Readiness is advisory; retry appropriate EINTR/EAGAIN according to API, not unbounded spinning. With edge-triggered readiness drain until would-block under a fairness budget; account for errors/hangup even when readable. For stream writes preserve remaining bytes; for packet writes follow exact atomicity/truncation semantics, never replay a partial datagram as a second fragment. Separate cancellation request, wakeup, worker exit and final close; prove no use-after-close or descriptor reuse.

Use the actual project contract and version-matched [primary sources](official-sources.md).

# Concurrency, queues and teardown

Bound pending connections, goroutines, packet queue bytes and UDP flow work by measured needs. Do not block stack callbacks on unbounded external I/O or hold locks across close callbacks. Stop ingress and new work, cancel and wake relay/socket I/O, drain permitted queues or release discarded packets, close endpoints and link/stack resources per actual contract, wait for workers. Do not infer completion from cancellation. Test errors, overload, close while blocked and repeated session switches.

Verify the actual selected version and [primary sources](official-sources.md).

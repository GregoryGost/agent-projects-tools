# Soak tests and resource baselines

Record baseline FD/socket/thread/goroutine count, memory/allocations/pools, timers and queues using allowed diagnostics; repeat connect/disconnect and steady/burst load with bounded duration. Distinguish GC/cache warmup from monotonic retention and measure after expected cleanup; one RSS value is not proof of leak. On timeout cancel/wake, verify owned workers stop and no old session I/O. Report actual duration and limits; no claim of indefinite stability.

Verify the actual selected version and [primary sources](official-sources.md).

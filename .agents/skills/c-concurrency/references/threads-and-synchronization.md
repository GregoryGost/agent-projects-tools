# Threads, locks and condition variables

- Use project-selected ISO C threads, POSIX pthreads, Win32 or other documented API. Verify availability, return conventions, error handling and feature/target requirements; do not treat these APIs as interchangeable.
- Identify protected state and lock ownership; acquire in a consistent order, unlock on all applicable exits, never destroy a locked or still-reachable synchronization object. Avoid blocking unrelated work or calling arbitrary callbacks while holding locks unless the contract proves reentrancy/deadlock safety.
- Condition-variable waits must use the associated predicate under the correct lock and recheck in a loop; notifications are not durable state. Establish readiness, timeout clock and wakeup semantics; handle timeout/error and spurious wakeups as supported.
- Mutex type, recursive/robust behavior, try-lock, rwlock fairness and semaphore count/ownership differ by API. Do not infer fairness or ownership from the name.
- Use bounded waiting/cancellation only as required; avoid arbitrary sleeps as synchronization, busy-spin by default, or introducing a worker system to solve a local issue.
- Check deadlocks, lock-order cycles, starvation, thread-local storage, safe library calls and interaction with callbacks/signals. Test deterministic interleavings where possible, and resource cleanup under failure. See thread-lifecycle-and-shutdown.md.

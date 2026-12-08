# Concurrent data structures

- Establish actual producer/consumer topology, state invariants, ownership, capacity, progress requirements and API semantics. Prefer existing queue/container guarded by an appropriate mutex over bespoke lock-free code unless a measured need and contract justify it.
- Linearization point and publication are distinct from lifetime; verify each enqueue/dequeue/read/write, full/empty invariant, wraparound and failure behavior. SPSC is not MPSC/MPMC; don't generalize a single-producer algorithm.
- Atomics on pointers/indices do not prevent use-after-free or ABA. Safe reclamation must be separately established (e.g. existing proven ownership scheme); do not introduce hazard pointers/epochs/refcounts casually or assume a tagged pointer alone solves reclamation.
- Lock-free, wait-free, obstruction-free and fairness claims require algorithm and platform evidence. A lock-free primitive does not establish lock-free end-to-end operation; allocations and callbacks may block.
- Check cancellation/shutdown while producers/consumers still hold references, draining policy, backpressure and bounded resource use only according to actual requirements.
- Derive tests from allowed operations and interleavings, verify invariants against a reference model, use supported TSan/stress tooling if authorized and active; no proof of absence from finite schedules.

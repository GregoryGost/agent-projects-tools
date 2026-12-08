# Data structures and invariant-driven selection

- Choose from existing project containers or a minimal representation using actual lookup/update/iteration needs, memory constraints, element ownership, stability and worst-case/typical cost. ISO C has no generic STL-like container API; do not import C++ or introduce a library by default.
- Fixed arrays: length, element extent and valid indexes. Dynamic arrays: count <= capacity, checked growth, allocation failure preserves old state, explicit pointer/iterator invalidation. Do not allocate based solely on unvalidated input.
- Lists and intrusive nodes: membership, next/prev consistency, sentinel handling, removal during iteration, uniqueness and node owner. Detach before release; do not reuse freed node pointers.
- Hash tables: equality/hash consistency, key ownership, load/growth thresholds, collisions and failure-atomic rehash. For untrusted inputs check resource limits appropriate to requirements, not an invented subsystem.
- Queues/stacks/ring buffers: bounded size, empty/full disambiguation, wrap arithmetic, overflow/underflow and element ownership. Do not infer a thread-safe queue from a single-threaded implementation.
- Trees: ordering, node ownership, valid traversal, rollback after failed insertion and recursion/stack bounds if relevant. Bitsets: checked index and width. Arenas/flexible array members: alignment, total size and bulk lifetime; avoid use if independent object release is required.
- Document mutation effects and API contracts. Test invariants after operations, empty/single/full cases, growth failure and teardown; use reference-model checks where useful. For concurrent variants use independently active c-concurrency; see core resource and arithmetic references.

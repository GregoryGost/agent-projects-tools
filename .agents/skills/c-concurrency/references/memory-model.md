# C memory model and race freedom

- Establish actual dialect and availability of C11+ atomics/threads or the selected documented platform model. Identify shared objects, accesses, atomic versus non-atomic operations, ownership, initialization and lifetime.
- A data race is conflicting accesses in different threads with at least one non-atomic and no required happens-before ordering (use exact standard wording); in ISO C it is UB. Concurrent reads of immutable live state can be safe when properly published.
- Reconstruct sequenced-before, modification order per atomic object, synchronizes-with and happens-before. Atomicity of one object does not serialize a multi-object invariant. A flag that is merely atomic does not automatically publish all data.
- Initialization/publication and reclamation are separate. Joining or a documented synchronization operation may establish visibility, but time delay, polling non-atomic state, volatile and compiler-only assumptions do not.
- Bit-fields may share a memory location; verify actual standard memory-location definition and locking discipline, not just distinct field names.
- A mutex protects the entire invariant only if every relevant access follows the same contract. Do not mix atomic and ordinary accesses to the same atomic state through casts.
- Document the proof and permitted interleavings. Use targeted concurrent tests and supported TSan when independently active testing overlay allows; no clean-run proof. Sources: ISO C11+ multithreaded execution/atomics, CERT CON, platform docs.

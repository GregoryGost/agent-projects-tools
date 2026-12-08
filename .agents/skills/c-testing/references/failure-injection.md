# Allocation and resource failure tests

- Enumerate acquired resources and state transitions; choose failures the existing API must handle. Allocation failure, partial init, short I/O, error return, timeout or thread creation failure are distinct cases; do not introduce new runtime behavior solely for tests.
- Prefer existing allocator/test doubles or supported link/test seam; avoid global process-wide interposition that unintentionally affects unrelated dependencies. No production allocator abstraction solely for speculative testing.
- Fail one relevant acquisition at a time; assert specified error, owner state and that previously acquired resources are released or retained correctly. For realloc failure verify original nonzero allocation/contents/ownership remain valid; zero-size policy separately.
- Test failure output contract and repeated lifecycle only where supported. Restore hooks, fixture state and temp resources even after assertion/failure; avoid actual system-wide OOM or uncontrolled resource exhaustion.
- Distinguish fault-injection mechanics from production behavior and report coverage gaps when a safe seam is unavailable; no fabricated failure pass.

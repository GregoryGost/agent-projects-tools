# Testing, critical review and evidence

Read actual stage contracts and trace success, reverse, local, failure and re-entry paths. Use table-driven route tests (overlap/equal prefix/static vs withdrawal), property/model tests for lookup/publication, malformed parser fuzz, concurrent updates, synthetic I/O, failure injection, isolated integration and egress observation when authorized. Verify policy tightening with a paused old sender and queued packet, not only lookup after publication. Exercise DNS/IPv6/unsupported behavior, recursion, fast path invalidation, resource overflow, cancellation and teardown. Record expected vs observed evidence and final snapshot; missing live capture or environment is NOT VERIFIED. Network-testing owns lab setup if independently active. Review fixtures are static scenarios, not an executable agent-evaluation harness.

Use the actual project contract and version-matched [primary sources](official-sources.md).

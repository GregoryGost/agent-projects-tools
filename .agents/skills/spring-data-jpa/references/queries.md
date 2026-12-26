# Queries and projections

Measure N+1 queries with realistic associations. Compare projections, entity graphs, join fetches and batching. Avoid pagination over collection fetch joins unless provider behavior and result bounds are proven. Page deterministic IDs then fetch the graph when appropriate. Inspect generated count queries.

Bulk modifying queries bypass managed state and may bypass version checks. Flush pending changes as needed before issuing them, then invalidate or refresh affected state without dropping unflushed work. Verify cache behavior and affected-row predicates explicitly.

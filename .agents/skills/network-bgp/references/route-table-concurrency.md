# Route publication and update consistency

Build effective routes from accepted candidates and project policy, publish a coherent view using appropriate locking/snapshot/transaction. Hold old state until readers complete; coordinate data-plane cache and restrictive change with active network-dataplane. Do not discard unrelated static path on BGP withdrawal or publish incomplete table on failure. Avoid arbitrary max-prefix or aggregation; choose memory and update budget from actual requirements. Benchmark lookup/update mix and validate race behavior.

Verify the actual selected version and [primary sources](official-sources.md).

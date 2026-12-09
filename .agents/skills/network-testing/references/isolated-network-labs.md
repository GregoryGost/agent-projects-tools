# Isolated network topology and ownership

Use an explicitly authorized test environment with client, optional router/NAT/impairment, and server separated by virtual links/namespaces or equivalent isolated runtime. Choose reserved test addresses and verify no production reachability, route or firewall changes. Record unique run identifier, owner of each namespace/interface/process and teardown path before creation. Shared kernel/resources still exist; namespaces are not full sandbox. Use actual platform constraints, no mandatory root or topology.

Verify the actual selected version and [primary sources](official-sources.md).

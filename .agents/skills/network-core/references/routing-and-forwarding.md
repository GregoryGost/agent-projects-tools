# Routing, policy and forwarding

Resolve destination using longest prefix within the selected routing table/policy; route priority/table selection and equal-prefix selection are separate. Verify next-hop reachability, source/interface and scope, recursive resolution, default/exclusion routes and return paths. RIB is control-plane knowledge; FIB is effective forwarding state, not necessarily a copy. Apply hop decrement and error semantics only at real router hops. Use network-dataplane when independently active for coherent multi-stage policy, cached decisions and updates; do not require BGP for static routes.

Use the actual project contract and version-matched [primary sources](official-sources.md).

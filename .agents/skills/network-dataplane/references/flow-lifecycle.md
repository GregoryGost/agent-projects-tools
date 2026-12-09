# Flow identity and lifecycle

Do not create a conntrack table for stateless forwarding or duplicate TCP stack state. In a stateful design define identity (family, addresses, ports or protocol-specific identifiers, direction, session, zone, NAT/relay context) and validity. Fragmented IP/ICMP and QUIC migration can violate simple 5-tuple assumptions; do not infer identity without evidence. Define create/reuse, half-close, FIN/RST, idle and absolute limits, error, cancellation, ownership, eviction and termination. Track both original and translated/relay paths where applicable. Bound flow count/work by declared budgets, not route count.

Use the actual project contract and version-matched [primary sources](official-sources.md).

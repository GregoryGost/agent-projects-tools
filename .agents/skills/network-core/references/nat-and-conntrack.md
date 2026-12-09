# NAT, mapping and return traffic

Separate address/port translation, mapping lifetime, filtering behavior and connection tracking; a NAT mapping is not authentication. Identify original and translated tuple, direction, protocol and zone, and return-path lookup. UDP mapping/timeout behavior varies; do not assume port preservation or hairpin support. Handle collision, expiry, rebinding, fragments and ICMP quotations with selected implementation. No blanket NAT or state table for stateless forwarding; verify actual reverse reachability, policy and observed egress.

Use the actual project contract and version-matched [primary sources](official-sources.md).

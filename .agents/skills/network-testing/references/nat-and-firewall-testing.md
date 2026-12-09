# NAT, firewall and rebinding scenarios

Use only isolated router/netns firewall rules and approved addresses. Model SNAT/DNAT mapping, inbound filter, port reuse, timeout/rebinding, reverse route and dropped unauthorized traffic. Capture both sides to verify translated tuple and actual policy. Do not flush shared conntrack/rules or weaken host policy. Test loss of mapping, port conflict, NAT-T/UDP tunnel change and IPv6 behavior where applicable. Clean up rules/state through owned namespace or scoped resources.

Verify the actual selected version and [primary sources](official-sources.md).

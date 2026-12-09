# Direct relay versus L3 forwarding

A TCP/UDP forwarder can terminate an incoming transport and initiate a separate socket; this differs from kernel routing/NAT and may change source address and path. Model both connection directions, half-close, response synthesis and allowed egress. Do not decrypt TLS merely for routing. If raw IP forwarding is selected, configure and verify actual IP forwarding and next hop. Explicitly handle unsupported ICMP, fragments, multicast or other protocols; a failed relay must not authorize bypass.

Verify the actual selected version and [primary sources](official-sources.md).

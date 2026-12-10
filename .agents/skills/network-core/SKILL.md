---
name: network-core
description: "Use for IPv4/IPv6, TCP/UDP/ICMP, socket I/O, NAT, routing, MTU/MSS, TUN/TAP, packet parsing, ownership and network diagnostics."
---

# Network Core

Language- and platform-neutral network fundamentals. Own protocol semantics and basic I/O/packet contracts, not an application's entire forwarding pipeline, VPN protocol implementation, DNS resolver or network test environment.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply network_core.md only when independently active. File presence, library installation or task mention is not activation. Preserve request routing, project ownership and validation gates.

## Workflow and engineering invariants

1. Identify actual host/router/relay roles, address families, transports, platform socket and interface contracts, topology, route authority and security policy. Separate physical, virtual and encapsulated paths; do not infer capabilities from package presence.
2. Use protocol-correct framing and I/O: TCP is a stream; UDP and packet-device reads preserve packet boundaries subject to the actual API. Handle short I/O, truncation, EOF, readiness, cancellation and ownership without treating send success as peer delivery. For edge-triggered I/O, explicitly reschedule unfinished ready work when a fairness budget expires.
3. Validate packet lengths, offsets, byte order, fragmentation and extension headers at trust boundaries or verify the selected parser's guarantees. Bound work, buffers, queues and timers; do not invent retransmission or protocol layers.
4. Resolve destination/next-hop, policy routing, source/interface selection, IPv4/IPv6, NAT and return paths; distinguish route lookup from peer reachability and allowed traffic. No unauthorized fallback, loops or assumptions about symmetric routes.
5. Derive MTU/MSS and PMTU behavior from actual links, encapsulation and address families; preserve applicable ICMP errors and minimum link-service constraints (including IPv6). Distinguish router forwarding from local origination and relay; never impose a fixed universal MTU or broad ICMP blocking.
6. Trace resource ownership, shutdown/wakeup and observability at actual packet boundaries; account for offload/capture effects. Validate authorized positive and failure paths; never equate ping, socket creation or successful build with all transport/data-plane acceptance.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, tool installation, implementation layers or permissions. Report findings with location, evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| Network roles and layer boundaries | references/network-architecture.md |
| IPv4 and IPv6 semantics | references/ipv4-ipv6.md |
| TCP stream and connection lifecycle | references/tcp.md |
| UDP datagram and congestion semantics | references/udp.md |
| ICMP, ICMPv6 and neighbor discovery | references/icmp-icmpv6.md |
| MTU, MSS and PMTU discovery | references/mtu-mss-fragmentation.md |
| NAT, mapping and return traffic | references/nat-and-conntrack.md |
| Socket lifecycle and options | references/socket-lifecycle.md |
| Readiness, deadlines and partial I/O | references/nonblocking-io.md |
| Routing, policy and forwarding | references/routing-and-forwarding.md |
| TUN/TAP and packet-device I/O | references/tun-tap.md |
| Packet parsing and binary representation | references/packet-parsing.md |
| Packet buffers, aliasing and ownership | references/packet-buffers.md |
| Network timers and resource state | references/network-state-and-timers.md |
| Network trust boundaries and overload | references/network-security.md |
| Offloads, batching and measured performance | references/network-performance.md |
| Packet analysis and evidence | references/packet-analysis.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active network-dataplane for end-to-end forwarding contracts, network-bgp for dynamic routes, network-dns for resolution, network-testing for labs and selected VPN/stack, language and platform skills for their specific interfaces. No OS, runtime or VPN is implied.

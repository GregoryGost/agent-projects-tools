# Critical review

- [ ] Identify actual host/router/relay roles, address families, transports, platform socket and interface contracts, topology, route authority and security policy. Separate physical, virtual and encapsulated paths; do not infer capabilities from package presence.
- [ ] Use protocol-correct framing and I/O: TCP is a stream; UDP and packet-device reads preserve packet boundaries subject to the actual API. Handle short I/O, truncation, EOF, readiness, cancellation and ownership without treating send success as peer delivery. For edge-triggered I/O, explicitly reschedule unfinished ready work when a fairness budget expires.
- [ ] Validate packet lengths, offsets, byte order, fragmentation and extension headers at trust boundaries or verify the selected parser's guarantees. Bound work, buffers, queues and timers; do not invent retransmission or protocol layers.
- [ ] Resolve destination/next-hop, policy routing, source/interface selection, IPv4/IPv6, NAT and return paths; distinguish route lookup from peer reachability and allowed traffic. No unauthorized fallback, loops or assumptions about symmetric routes.
- [ ] Derive MTU/MSS and PMTU behavior from actual links, encapsulation and address families; preserve applicable ICMP errors and minimum link-service constraints (including IPv6). Distinguish router forwarding from local origination and relay; never impose a fixed universal MTU or broad ICMP blocking.
- [ ] Trace resource ownership, shutdown/wakeup and observability at actual packet boundaries; account for offload/capture effects. Validate authorized positive and failure paths; never equate ping, socket creation or successful build with all transport/data-plane acceptance.

- [ ] Read the affected implementation, configuration, callers and tests; distinguish observations from assumptions.
- [ ] Challenge each proposed finding against actual contracts and applicable upstream versions. Identify concrete failing scenarios, not only style preferences.
- [ ] Exercise relevant authorized positive, negative and teardown paths on the final saved snapshot; record command, environment, expected/observed result and unverified checks.
- [ ] No credential or payload disclosure, live network changes, extra tools, or unauthorized expansion of scope.

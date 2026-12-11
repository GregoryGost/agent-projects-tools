---
name: network-testing
description: "Use for isolated network integration tests, namespaces/veth, netem, packet fixtures/fuzzing, tcpdump/pcap, VPN/BGP/DNS negative paths and network load/cleanup."
---

# Network Testing

Own network test design, isolated environments, evidence and resource cleanup. Language-specific testing, protocol engines and platform device policy belong to independently active specialists. No requirement for Linux, root, a VPN or all protocols.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply network_testing.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Derive relevant scenario matrix from actual topology, protocols, address families, policy, failure modes, ownership and performance requirements; separate unit/model, synthetic packet, integration, interoperability and load evidence.
2. Use only project-authorized isolated environment/endpoints and commands; inspect privileges and resource ownership first. Do not modify host routes/firewall, connect production peers, install tools, capture live traffic or emit route announcements without scope authorization.
3. Make labs reproducible with explicit topology, interfaces, routes, versions, seed/impairments, endpoint readiness and expected outcomes. Verify isolation before injecting faults; test both directions and observe relevant egress, not only ping/config state.
4. Exercise applicable malformed/loss/delay/reorder/MTU/NAT/route update/DNS/IPv6/teardown paths; assert no unauthorized fallback and explicit resource cleanup. Bound tests, load, queue/work and retries; preserve project-selected failure policy.
5. Capture and analyze authorized traffic with interface/direction, filter, snaplen, time, drops and offload limitations; redact sensitive traffic. Record performance conditions and metrics with actual baseline; no invented thresholds or proof from one run.
6. Stop only exclusively owned test processes/namespaces/interfaces/qdiscs/captures via verified shutdown on success/error/timeout; recheck resources, preserve shared services. Record exact commands, final snapshot, expected/observed and NOT VERIFIED for missing evidence.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| Network test strategy and evidence | references/network-test-strategy.md |
| Isolated network topology and ownership | references/isolated-network-labs.md |
| Linux namespaces, veth and bridges | references/network-namespaces.md |
| netem impairment design | references/netem-fault-injection.md |
| NAT, firewall and rebinding scenarios | references/nat-and-firewall-testing.md |
| Transport and packet-I/O scenarios | references/tcp-udp-testing.md |
| MTU, fragmentation and IPv4/IPv6 | references/mtu-and-ip-family-testing.md |
| tcpdump, pcap and evidence | references/packet-capture.md |
| Packet analysis and fixtures | references/packet-analysis.md |
| Parser and routing property tests | references/protocol-fuzzing.md |
| VPN interoperability and session failure | references/vpn-interoperability.md |
| Route update and BGP tests | references/routing-and-bgp-testing.md |
| DNS policy and leak scenarios | references/dns-and-leak-testing.md |
| Handover, loss and recovery | references/network-handover-testing.md |
| Throughput, latency and load methodology | references/throughput-and-load-testing.md |
| Soak tests and resource baselines | references/soak-and-resource-testing.md |
| Test cleanup and ownership | references/test-environment-cleanup.md |
| CI and environment limitations | references/ci-network-testing.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active network-dataplane for packet-flow invariants, protocol/VPN/stack/DNS/BGP skills for expected semantics, language-specific testing and android-testing for device validation. No mandatory privilege escalation, tools, live services or platform.

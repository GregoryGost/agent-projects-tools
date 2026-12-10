---
name: gvisor-netstack
description: "Use for gVisor standalone netstack, NIC/link/transport endpoints, PacketBuffer references, TCP/UDP forwarders, gonet, userspace relay and forwarding."
---

# gVisor Netstack

Own the Go userspace stack integration and exact gVisor netstack contracts, not the whole gVisor sandbox/runsc runtime, generic VPN routing or a new transport protocol.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply gvisor_netstack.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md
- go-core
- .agents/rules/go_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Identify exact gVisor module revision, Go/toolchain compatibility, selected stack protocols, NIC/link endpoints, addresses, route table, transport endpoints and actual platform. Treat APIs as revision-dependent; standalone netstack does not imply runsc sandbox isolation.
2. Prove packet injection/egress, PacketBuffer refs, views, headroom and mutation contracts for each API and error path. Bound queues and work; no premature reuse, double DecRef, or unsupported zero-copy.
3. Distinguish IP forwarding from TCP/UDP relay and local delivery. Verify actual route, address ownership, forwarding, spoofing/promiscuous settings, endpoint/source selection and allowed egress; no universal raw-IP capability from relay.
4. Follow exact TCP ForwarderRequest completion and endpoint creation contract, UDP forwarder separately, waiter/readiness and gonet semantics. Bound pending requests and flows, handle deadlines, partial stream I/O, datagram boundaries, half-close and cancellation.
5. Close endpoints, wake blocked I/O, drain/release buffers, remove link resources and wait for actual worker completion in verified order. Account for MTU/checksums/offload and protocol/family limitations; no fallback bypass.
6. Verify authorized actual stack with positive/negative traffic, malformed packets, unsupported protocol/family, concurrent teardown and resource checks; record selected version and actual data path rather than build alone.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| Userspace TCP/IP architecture | references/netstack-architecture.md |
| Stack initialization and NIC lifecycle | references/stack-initialization.md |
| Channel, FD and custom link endpoints | references/link-endpoints.md |
| PacketBuffer and buffer ownership | references/packet-buffers.md |
| Packet injection and outbound delivery | references/packet-injection.md |
| TCP forwarder request lifecycle | references/tcp-forwarder.md |
| UDP forwarder and session handling | references/udp-forwarder.md |
| Transport endpoints, gonet and readiness | references/transport-endpoints.md |
| Direct relay versus L3 forwarding | references/direct-forwarding.md |
| Route table, address and protection policy | references/routing-and-forwarding.md |
| Concurrency, queues and teardown | references/concurrency-and-cleanup.md |
| MTU, checksum and offload integration | references/mtu-and-checksums.md |
| Revision compatibility and runtime evidence | references/version-compatibility-and-diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active network-dataplane for end-to-end forwarding and leak policy, wireguard-go/lwip-expert only if actually integrated, android-vpn for platform routing and socket protection, go-testing/go-security/go-observability and network-testing for relevant checks. No platform, container runtime or protocol is implied.

# gVisor Netstack rules

Activate only through exact gvisor_netstack.md Active Rules entry, gvisor-netstack Active Stack Profiles entry, or enabled gVisor Netstack Profile naming the exact pair. File presence is not activation.

## Required skills

- gvisor-netstack
- network-core
- go-core

Required rules (independently active):
- .agents/rules/network_core.md
- .agents/rules/go_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Identify exact gVisor module revision, Go/toolchain compatibility, selected stack protocols, NIC/link endpoints, addresses, route table, transport endpoints and actual platform. Treat APIs as revision-dependent; standalone netstack does not imply runsc sandbox isolation.
- Prove packet injection/egress, PacketBuffer refs, views, headroom and mutation contracts for each API and error path. Bound queues and work; no premature reuse, double DecRef, or unsupported zero-copy.
- Distinguish IP forwarding from TCP/UDP relay and local delivery. Verify actual route, address ownership, forwarding, spoofing/promiscuous settings, endpoint/source selection and allowed egress; no universal raw-IP capability from relay.
- Follow exact TCP ForwarderRequest completion and endpoint creation contract, UDP forwarder separately, waiter/readiness and gonet semantics. Bound pending requests and flows, handle deadlines, partial stream I/O, datagram boundaries, half-close and cancellation.
- Close endpoints, wake blocked I/O, drain/release buffers, remove link resources and wait for actual worker completion in verified order. Account for MTU/checksums/offload and protocol/family limitations; no fallback bypass.
- Verify authorized actual stack with positive/negative traffic, malformed packets, unsupported protocol/family, concurrent teardown and resource checks; record selected version and actual data path rather than build alone.

- Use focused gvisor-netstack references. Coordinate with independently active network-dataplane for end-to-end forwarding and leak policy, wireguard-go/lwip-expert only if actually integrated, android-vpn for platform routing and socket protection, go-testing/go-security/go-observability and network-testing for relevant checks. No platform, container runtime or protocol is implied.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

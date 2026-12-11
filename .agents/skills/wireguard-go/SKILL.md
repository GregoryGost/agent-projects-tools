---
name: wireguard-go
description: "Use for wireguard-go device/peer lifecycle, TUN, conn.Bind, UDP transport, AllowedIPs, handshake, roaming, session state, routing and key handling."
---

# WireGuard Go

Own integration of the upstream Go WireGuard implementation and its adapters. Not a new crypto design, operating-system routing manager, TCP transport or generic VPN policy engine.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply wireguard_go.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md
- go-core
- .agents/rules/go_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Identify exact Go module revision, device/TUN/Bind implementation, peer/config ownership, OS capabilities, addresses, endpoint route and supported protocol. Verify actual upstream APIs and license.
2. Preserve upstream WireGuard cryptography, handshake, rekey, timers and UDP semantics; no homemade crypto, TCP switch, parallel rekey or protocol downgrade. Distinguish device started, peer handshake, and observed data plane.
3. Prove tun.Device and conn.Bind buffer/offset/batch, event, socket and Close/wakeup contracts for the selected revision. Bound queues and ensure cleanup of device, peers, TUN, UDP sockets and goroutines without double close.
4. Reconcile OS or app routes and AllowedIPs (outbound longest prefix and inbound source authorization) including IPv6/default/exclusions, peer overlap and outer endpoint reachability. Prevent routing loops and unauthorized fallback during config updates and handover.
5. Protect and bind outer sockets only as selected platform requires; handle roaming, NAT keepalive, key changes, session generation and stale callbacks. Redact keys and configuration dumps.
6. Verify authorized interoperable peer handshake and real traffic in both directions, negative AllowedIPs, loss/rekey, network change, MTU, teardown and resource balance; report limitations.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| WireGuard protocol and cryptokey routing | references/wireguard-architecture.md |
| Device, peer and lifecycle | references/device-lifecycle.md |
| tun.Device packet I/O | references/tun-device.md |
| conn.Bind and receive functions | references/conn-bind.md |
| AllowedIPs and routing integration | references/allowed-ips.md |
| Configuration, UAPI and peer changes | references/peer-management.md |
| Handshake, rekey, timers and keepalive | references/session-and-handshake.md |
| Endpoint roaming and network handover | references/endpoints-and-handover.md |
| WireGuard key and configuration security | references/key-management.md |
| Packet processing, MTU and batching | references/packet-processing-and-batching.md |
| Socket, FD and goroutine ownership | references/resource-management.md |
| WireGuard diagnostics and validation | references/diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active network-dataplane, android-vpn, network-bgp, network-dns, network-testing, go-testing/go-security and go-cgo when actually used. No Android, BGP, TUN implementation or cgo is implied.

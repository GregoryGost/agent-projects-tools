# WireGuard Go rules

Activate only through exact wireguard_go.md Active Rules entry, wireguard-go Active Stack Profiles entry, or enabled WireGuard Go Profile naming the exact pair. File presence is not activation.

## Required skills

- wireguard-go
- network-core
- go-core

Required rules (independently active):
- .agents/rules/network_core.md
- .agents/rules/go_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Identify exact Go module revision, device/TUN/Bind implementation, peer/config ownership, OS capabilities, addresses, endpoint route and supported protocol. Verify actual upstream APIs and license.
- Preserve upstream WireGuard cryptography, handshake, rekey, timers and UDP semantics; no homemade crypto, TCP switch, parallel rekey or protocol downgrade. Distinguish device started, peer handshake, and observed data plane.
- Prove tun.Device and conn.Bind buffer/offset/batch, event, socket and Close/wakeup contracts for the selected revision. Bound queues and ensure cleanup of device, peers, TUN, UDP sockets and goroutines without double close.
- Reconcile OS or app routes and AllowedIPs (outbound longest prefix and inbound source authorization) including IPv6/default/exclusions, peer overlap and outer endpoint reachability. Prevent routing loops and unauthorized fallback during config updates and handover.
- Protect and bind outer sockets only as selected platform requires; handle roaming, NAT keepalive, key changes, session generation and stale callbacks. Redact keys and configuration dumps.
- Verify authorized interoperable peer handshake and real traffic in both directions, negative AllowedIPs, loss/rekey, network change, MTU, teardown and resource balance; report limitations.

- Use focused wireguard-go references. Coordinate with independently active network-dataplane, android-vpn, network-bgp, network-dns, network-testing, go-testing/go-security and go-cgo when actually used. No Android, BGP, TUN implementation or cgo is implied.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

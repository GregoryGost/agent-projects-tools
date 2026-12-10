---
name: android-vpn
description: "Use for VpnService, VpnManager, TUN and FD ownership, protected sockets, underlying networks, split tunneling, VPN session lifecycle, foreground services, reconnect and leak testing."
---

# Android VPN

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_vpn.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- android-core
- .agents/rules/android_core.md
- android-security
- .agents/rules/android_security.md
- network-core
- .agents/rules/network_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering defaults

1. Determine backend (platform-managed profile or app-owned VpnService engine), device/target API, consent, manifest, routing/DNS/IPv6 policy, permissions, session owner and actual engine contract. Do not equate VpnManager with arbitrary TUN or routing access.
2. Obtain documented user authorization and handle revocation and competing VPNs. Check protect and establish outcomes, foreground-service type/eligibility/start restrictions, notification and always-on/lockdown constraints; do not bypass OS/user policy.
3. For app-owned VPN, prove each TUN FD/socket owner, transfer point, blocking/wakeup and stop/drain semantics. Serialize session transitions and reject stale callbacks; no CONNECTED solely from TUN establishment or start request, no DISCONNECTED solely from cancellation request.
4. Define protected transport and selected underlying Network, address families, routes, DNS, MTU, per-app scope, bypass and fail-open/fail-closed behavior on startup, handover, failure and stop. No silent policy weakening or traffic leakage; verify effective data path.
5. Handle network replacement, loss, user stop, process death, Doze, profile changes, retry bounds and resource cleanup. No unapproved perpetual wake locks, polling, privilege escalation or protocol change.
6. Use project-authorized isolated device and network tests with actual backend, relevant API and negative paths. Report exact scenario/artifact, observed path and NOT VERIFIED for missing required checks; preserve sensitive traffic and credentials.

Load only relevant references. Verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| VPN architecture and backend selection | references/vpn-architecture-and-backends.md |
| VpnService lifecycle | references/vpn-service-lifecycle.md |
| VPN consent and permissions | references/vpn-consent-and-permissions.md |
| TUN and packet processing | references/tun-and-packet-processing.md |
| TUN FD ownership | references/tun-fd-ownership.md |
| Protected transport and routing loops | references/socket-protection-and-routing-loops.md |
| Underlying networks and Network API | references/network-api-and-underlying-networks.md |
| Split tunneling and routing | references/split-tunneling-and-routing.md |
| Dynamic routes and TUN replacement | references/dynamic-route-updates.md |
| DNS, IPv6 and traffic leaks | references/dns-and-traffic-leaks.md |
| Connection state and session ownership | references/connection-state-machine.md |
| Reconnect and network handover | references/reconnection-and-network-handover.md |
| VPN foreground service and notifications | references/foreground-service-and-notifications.md |
| Always-on VPN and lockdown | references/always-on-and-lockdown.md |
| Sleep, Doze and power management | references/sleep-doze-and-power-management.md |
| Platform IKEv2 via VpnManager | references/platform-ikev2.md |
| Custom VPN engine contract | references/custom-vpn-protocol-backends.md |
| Profile switching and configuration | references/profile-switching-and-configuration.md |
| Endpoint preconditions and pre-connect work | references/endpoint-preconditions.md |
| VPN performance and MTU | references/network-performance-and-mtu.md |
| VPN testing and diagnostics | references/vpn-testing-and-diagnostics.md |
| VPN distribution policy | references/vpn-distribution-policy.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Coordinate with independently active kotlin-coroutines/kotlin-flow, android-ndk-jni/go-cgo for actual native engines, android-gradle for packaging, android-testing for device verification and android-compose for UI. Coordinate with independently active network-dataplane for end-to-end packet paths and policy updates, network-bgp for dynamic routes, network-dns for resolver semantics, selected protocol/stack skills for engine contracts and network-testing for isolated traffic evidence. Network-core owns general protocol/socket/MTU concepts; Android VPN retains platform-specific routing, protect/bind, consent, session and lifecycle. No protocol, BGP client, Go, NDK, UI, rooting or device administration is implied.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.

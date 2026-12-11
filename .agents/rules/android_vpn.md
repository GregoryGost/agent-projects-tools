# Android VPN rules

Activate only through exact android_vpn.md Active Rules entry, android-vpn Active Stack Profiles entry, or enabled Android VPN Profile naming the exact pair. File presence is not activation.

## Required skills

- android-vpn
- android-core
- android-security
- network-core

Required rules (independently active):
- .agents/rules/android_core.md
- .agents/rules/android_security.md
- .agents/rules/network_core.md

Validate the complete transitive dependency closure through material_dependencies.md.

## Engineering constraints

- Determine backend (platform-managed profile or app-owned VpnService engine), device/target API, consent, manifest, routing/DNS/IPv6 policy, permissions, session owner and actual engine contract. Do not equate VpnManager with arbitrary TUN or routing access.
- Obtain documented user authorization and handle revocation and competing VPNs. Check protect and establish outcomes, foreground-service type/eligibility/start restrictions, notification and always-on/lockdown constraints; do not bypass OS/user policy.
- For app-owned VPN, prove each TUN FD/socket owner, transfer point, blocking/wakeup and stop/drain semantics. Serialize session transitions and reject stale callbacks; no CONNECTED solely from TUN establishment or start request, no DISCONNECTED solely from cancellation request.
- Define protected transport and selected underlying Network, address families, routes, DNS, MTU, per-app scope, bypass and fail-open/fail-closed behavior on startup, handover, failure and stop. No silent policy weakening or traffic leakage; verify effective data path.
- Handle network replacement, loss, user stop, process death, Doze, profile changes, retry bounds and resource cleanup. No unapproved perpetual wake locks, polling, privilege escalation or protocol change.
- Use project-authorized isolated device and network tests with actual backend, relevant API and negative paths. Report exact scenario/artifact, observed path and NOT VERIFIED for missing required checks; preserve sensitive traffic and credentials.
- Coordinate with independently active kotlin-coroutines/kotlin-flow, android-ndk-jni/go-cgo for actual native engines, android-gradle for packaging, android-testing for device verification and android-compose for UI. Coordinate with independently active network-dataplane, network-bgp, network-dns, selected VPN/network-stack skills and network-testing for their domains. Android VPN retains platform-specific routing, protect/bind, consent and lifecycle; network-core owns general protocol/socket/MTU concepts. No protocol, BGP client, Go, NDK, UI, rooting or device administration is implied.
- Use focused android-vpn references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.

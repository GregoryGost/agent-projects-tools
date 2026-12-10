---
name: ipsec-strongswan
description: "Use for IPsec, IKEv1/v2, strongSwan libcharon/libipsec, SA/policy ownership, NAT-T, rekey, authentication, traffic selectors and kernel/userspace backends."
---

# IPsec strongSwan

Own strongSwan C integration and IPsec/IKE protocol correctness. Not a generic system administration profile or authorization to change live VPN peers. IKEv1 is a legacy compatibility exception, not the new-system default.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply ipsec_strongswan.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md
- c-core
- .agents/rules/c_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Establish exact strongSwan tag, selected backend (kernel XFRM or userspace), build/plugins, negotiated IKE/ESP version, peer/authentication requirements, traffic selectors, platform and library ABI. Treat internal libcharon/libipsec APIs as version-dependent; verify distribution licensing.
2. Separate IKE SA, directional IPsec SAs and IKEv2 CHILD SA pair, SPD/SAD, transport/tunnel modes and actual routing. Verify the actual backend's mode/protocol/ESN/IPComp/encapsulation capability before selecting a design, particularly transport-mode L2TP/IPsec versus upstream tunnel-mode-only libipsec. Installation of SA or successful IKE negotiation alone is not data-plane acceptance.
3. Prefer IKEv2 for new designs; IKEv1 only for explicit approved interoperability with RFC 9395 deprecation understood. Select proposals, PFS, authentication and identity checks according to current standards and actual policy; no custom crypto, automatic downgrade or secret logging.
4. Handle NAT-T demultiplexing, outer socket routing, selector narrowing, rekey/reauth, DPD and MOBIKE as supported by negotiated mode and selected backend. Distinguish NAT keepalive from liveness; preserve permitted traffic during change and prevent plaintext fallback.
5. Prove library initialization, plugins, per-SA ownership, callbacks, job/thread shutdown and packet buffer lifetime. Bound resources and fail safely on backend/route/SA failure; account for kernel-libipsec buffering/performance limitations.
6. Validate authorized peer interoperability, selected proposals, SA and actual protected data paths in both directions, rekey, network loss, NAT, teardown and negative authentication/selector cases. No production changes or claiming success from config alone.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| IPsec architecture and security associations | references/ipsec-architecture.md |
| IKEv1 and legacy interoperability | references/ikev1.md |
| IKEv2 exchanges and authentication state | references/ikev2.md |
| strongSwan components and plugin selection | references/strongswan-architecture.md |
| libcharon threading and lifecycle | references/libcharon-integration.md |
| libipsec and kernel backend boundaries | references/libipsec-integration.md |
| SA installation, traffic selectors and modes | references/security-associations.md |
| Rekey, reauthentication and SA lifetime | references/rekey-and-reauthentication.md |
| NAT-T, UDP demultiplexing and liveness | references/nat-traversal.md |
| Authentication, proposals and crypto policy | references/authentication-and-cryptographic-policies.md |
| MOBIKE, DPD and network recovery | references/mobike-and-recovery.md |
| L2TP/IPsec integration boundary | references/l2tp-ipsec-integration.md |
| VICI, configuration and operational evidence | references/vici-management.md |
| Build, ABI and licensing | references/plugin-build-and-licensing.md |
| IPsec diagnostics and failure isolation | references/diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active network-dataplane for end-to-end forwarding, lwip-expert for PPP/L2TP, android-vpn for platform policy, go-cgo/android-ndk-jni for actual cross-language ownership, c-build/cmake-core for builds and network-testing for labs. No L2TP, Go, Android, VICI or particular backend is implied.

# IPsec strongSwan rules

Activate only through exact ipsec_strongswan.md Active Rules entry, ipsec-strongswan Active Stack Profiles entry, or enabled IPsec strongSwan Profile naming the exact pair. File presence is not activation.

## Required skills

- ipsec-strongswan
- network-core
- c-core

Required rules (independently active):
- .agents/rules/network_core.md
- .agents/rules/c_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Establish exact strongSwan tag, selected backend (kernel XFRM or userspace), build/plugins, negotiated IKE/ESP version, peer/authentication requirements, traffic selectors, platform and library ABI. Treat internal libcharon/libipsec APIs as version-dependent; verify distribution licensing.
- Separate IKE SA, directional IPsec SAs and IKEv2 CHILD SA pair, SPD/SAD, transport/tunnel modes and actual routing. Verify the actual backend's mode/protocol/ESN/IPComp/encapsulation capability before selecting a design, particularly transport-mode L2TP/IPsec versus upstream tunnel-mode-only libipsec. Installation of SA or successful IKE negotiation alone is not data-plane acceptance.
- Prefer IKEv2 for new designs; IKEv1 only for explicit approved interoperability with RFC 9395 deprecation understood. Select proposals, PFS, authentication and identity checks according to current standards and actual policy; no custom crypto, automatic downgrade or secret logging.
- Handle NAT-T demultiplexing, outer socket routing, selector narrowing, rekey/reauth, DPD and MOBIKE as supported by negotiated mode and selected backend. Distinguish NAT keepalive from liveness; preserve permitted traffic during change and prevent plaintext fallback.
- Prove library initialization, plugins, per-SA ownership, callbacks, job/thread shutdown and packet buffer lifetime. Bound resources and fail safely on backend/route/SA failure; account for kernel-libipsec buffering/performance limitations.
- Validate authorized peer interoperability, selected proposals, SA and actual protected data paths in both directions, rekey, network loss, NAT, teardown and negative authentication/selector cases. No production changes or claiming success from config alone.

- Use focused ipsec-strongswan references. Coordinate with independently active network-dataplane for end-to-end forwarding, lwip-expert for PPP/L2TP, android-vpn for platform policy, go-cgo/android-ndk-jni for actual cross-language ownership, c-build/cmake-core for builds and network-testing for labs. No L2TP, Go, Android, VICI or particular backend is implied.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

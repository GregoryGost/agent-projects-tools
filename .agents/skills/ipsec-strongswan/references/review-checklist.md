# Critical review

- [ ] Establish exact strongSwan tag, selected backend (kernel XFRM or userspace), build/plugins, negotiated IKE/ESP version, peer/authentication requirements, traffic selectors, platform and library ABI. Treat internal libcharon/libipsec APIs as version-dependent; verify distribution licensing.
- [ ] Separate IKE SA, directional IPsec SAs and IKEv2 CHILD SA pair, SPD/SAD, transport/tunnel modes and actual routing. Verify the actual backend's mode/protocol/ESN/IPComp/encapsulation capability before selecting a design, particularly transport-mode L2TP/IPsec versus upstream tunnel-mode-only libipsec. Installation of SA or successful IKE negotiation alone is not data-plane acceptance.
- [ ] Prefer IKEv2 for new designs; IKEv1 only for explicit approved interoperability with RFC 9395 deprecation understood. Select proposals, PFS, authentication and identity checks according to current standards and actual policy; no custom crypto, automatic downgrade or secret logging.
- [ ] Handle NAT-T demultiplexing, outer socket routing, selector narrowing, rekey/reauth, DPD and MOBIKE as supported by negotiated mode and selected backend. Distinguish NAT keepalive from liveness; preserve permitted traffic during change and prevent plaintext fallback.
- [ ] Prove library initialization, plugins, per-SA ownership, callbacks, job/thread shutdown and packet buffer lifetime. Bound resources and fail safely on backend/route/SA failure; account for kernel-libipsec buffering/performance limitations.
- [ ] Validate authorized peer interoperability, selected proposals, SA and actual protected data paths in both directions, rekey, network loss, NAT, teardown and negative authentication/selector cases. No production changes or claiming success from config alone.

- [ ] Where L2TP/IPsec is selected, prove backend support for required mode and both directions before acceptance; test matching cleartext and wrong association/port rejection, SA loss and no unsafe fallback. Unsupported required capability is a design blocker, not inferred from IKE success.
- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.

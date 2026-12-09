# Critical review

- [ ] Identify exact implementation/revision, peer roles/ASN, address families/capabilities, topology, TCP reachability and policy. Distinguish session Established from complete eligible routes and effective FIB.
- [ ] Use protocol-correct OPEN/UPDATE/KEEPALIVE/NOTIFICATION handling, applicable extensions and error behavior. Prefer existing stack for BGP FSM and best path; no manual parser or universal vendor-specific tie-break order without evidence.
- [ ] Apply explicit import/export policies and safe eBGP defaults per RFC 8212; validate next hop, prefix/attributes, default route and route-leak prevention. Select RPKI, max-prefix, aggregation and graceful restart only per declared policy and actual capability; do not invent route limits.
- [ ] Separate received candidates, accepted/selected RIB and effective FIB; reconcile source-specific UPDATE/WITHDRAW, alternatives, peer loss and stale routes. Snapshot/event consistency and publication must avoid partial or old-session state.
- [ ] Use GoBGP APIs for selected version and BART only as prefix lookup structure, not BGP RIB or best path. Prove concurrent table reads/writes, value immutability and lifetime. Keep BGP control/bootstrap reachability and data-plane policy consistent.
- [ ] Verify authorized peers, route import/export, effective FIB and actual forwarding; test overlap, withdrawal, static alternative, peer restart, bad policy and concurrent updates; never announce live test routes without authorization.

- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.

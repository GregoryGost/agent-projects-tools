# Network BGP rules

Activate only through exact network_bgp.md Active Rules entry, network-bgp Active Stack Profiles entry, or enabled Network BGP Profile naming the exact pair. File presence is not activation.

## Required skills

- network-bgp
- network-core

Required rules (independently active):
- .agents/rules/network_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Identify exact implementation/revision, peer roles/ASN, address families/capabilities, topology, TCP reachability and policy. Distinguish session Established from complete eligible routes and effective FIB.
- Use protocol-correct OPEN/UPDATE/KEEPALIVE/NOTIFICATION handling, applicable extensions and error behavior. Prefer existing stack for BGP FSM and best path; no manual parser or universal vendor-specific tie-break order without evidence.
- Apply explicit import/export policies and safe eBGP defaults per RFC 8212; validate next hop, prefix/attributes, default route and route-leak prevention. Select RPKI, max-prefix, aggregation and graceful restart only per declared policy and actual capability; do not invent route limits.
- Separate received candidates, accepted/selected RIB and effective FIB; reconcile source-specific UPDATE/WITHDRAW, alternatives, peer loss and stale routes. Snapshot/event consistency and publication must avoid partial or old-session state.
- Use GoBGP APIs for selected version and BART only as prefix lookup structure, not BGP RIB or best path. Prove concurrent table reads/writes, value immutability and lifetime. Keep BGP control/bootstrap reachability and data-plane policy consistent.
- Verify authorized peers, route import/export, effective FIB and actual forwarding; test overlap, withdrawal, static alternative, peer restart, bad policy and concurrent updates; never announce live test routes without authorization.

- Use focused network-bgp references. When independently active, network-dataplane owns coherent packet processing and final egress enforcement; go-core/go-testing for GoBGP/BART code, android-vpn and selected VPN engines for route application, network-testing for isolated peers. No BGP library or Go is implied by generic BGP use.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

---
name: network-bgp
description: "Use for BGP sessions, AFI/SAFI, route policy, RIB/FIB, GoBGP integration, BART prefix tables, update/withdraw reconciliation and dynamic routing."
---

# Network BGP

Own dynamic routing control-plane correctness, BGP and optional GoBGP/BART implementation details. Not a generic packet pipeline or VPN. Protocol-level work is language-neutral; Go-specific implementation coordinates with independently active go-core.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply network_bgp.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Identify exact implementation/revision, peer roles/ASN, address families/capabilities, topology, TCP reachability and policy. Distinguish session Established from complete eligible routes and effective FIB.
2. Use protocol-correct OPEN/UPDATE/KEEPALIVE/NOTIFICATION handling, applicable extensions and error behavior. Prefer existing stack for BGP FSM and best path; no manual parser or universal vendor-specific tie-break order without evidence.
3. Apply explicit import/export policies and safe eBGP defaults per RFC 8212; validate next hop, prefix/attributes, default route and route-leak prevention. Select RPKI, max-prefix, aggregation and graceful restart only per declared policy and actual capability; do not invent route limits.
4. Separate received candidates, accepted/selected RIB and effective FIB; reconcile source-specific UPDATE/WITHDRAW, alternatives, peer loss and stale routes. Snapshot/event consistency and publication must avoid partial or old-session state.
5. Use GoBGP APIs for selected version and BART only as prefix lookup structure, not BGP RIB or best path. Prove concurrent table reads/writes, value immutability and lifetime. Keep BGP control/bootstrap reachability and data-plane policy consistent.
6. Verify authorized peers, route import/export, effective FIB and actual forwarding; test overlap, withdrawal, static alternative, peer restart, bad policy and concurrent updates; never announce live test routes without authorization.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| BGP architecture and session FSM | references/bgp-architecture.md |
| BGP messages, attributes and errors | references/bgp-messages.md |
| Best path, next hop and multiprotocol routing | references/best-path-selection.md |
| RIB/FIB and route-source reconciliation | references/rib-and-fib.md |
| Import/export policy and defaults | references/route-policies.md |
| GoBGP embedding and API contracts | references/gobgp-integration.md |
| Snapshot and route-event reconciliation | references/gobgp-api-and-events.md |
| BART prefix lookup and concurrency | references/bart-routing-table.md |
| Route publication and update consistency | references/route-table-concurrency.md |
| Peer loss, graceful restart and stale paths | references/graceful-restart.md |
| Routing security and route leaks | references/bgp-security.md |
| Dynamic routes in a VPN | references/vpn-split-routing.md |
| BGP diagnostics and acceptance | references/diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

When independently active, network-dataplane owns coherent packet processing and final egress enforcement; go-core/go-testing for GoBGP/BART code, android-vpn and selected VPN engines for route application, network-testing for isolated peers. No BGP library or Go is implied by generic BGP use.

---
name: network-dataplane
description: "Use for packet-flow architecture, kernel/userspace forwarding, tunnel/relay paths, classification, FIB publication, flow invalidation, fast paths, resource ownership and loop/leak review."
---

# Network Data Plane

Own the end-to-end Packet Flow / Packet Processing Pipeline contract of nontrivial data planes. Applicable to host, router, VPN, kernel, userspace or hybrid designs. Do not require a fixed RouterOS/Linux chain order, BGP, TUN, NAT, conntrack, relay, custom network stack or a new architecture document when an adequate contract exists. Do not implement protocol engines or project-specific policy on this skill's authority.

Read AGENTS.md, CODEX_PROJECT.md and actual relevant source/configuration. Apply network_dataplane.md only when independently active. File presence, library installation or task mention is not activation. Preserve request routing, project ownership and validation gates.

## Required Dependencies

- network-core

Validate the complete transitive closure before applying this skill; every required material must be independently active.

## Workflow and engineering invariants

1. Reconstruct actual ingress, reverse, local/control, inner/outer and egress packet paths from source/config/tests; distinguish forwarding, local delivery and TCP/UDP relay. For a nontrivial data plane document the contract in existing architecture docs or a scoped authorized document, not during read-only review.
2. Specify stage inputs, ownership, trust boundary, validated metadata, actions, next stage, error and re-entry. All applicable session and protection gates must hold for fast/cached paths, local services, control traffic and every egress. Never trust packet labels as authorization.
3. Separate control plane RIB/policy from forwarding FIB; make lookup, LPM/priority/next-hop, route sources, bootstrap, default/unsupported/failure behavior explicit. Publish coherent applicable state and reject stale sessions; no BGP best-path or external RPC per packet, no invented route limit or aggregation.
4. Define stateless versus flow-based behavior and update/withdraw/peer loss/network change/profile switch semantics. Prove lifetime and consistency of state, flow cache and queued packets; for policy tightening specify enforcement boundary and synchronize final egress. Distinguish application submission from downstream engine/kernel/device queues and physical transmission; prove the claimed cutoff at that boundary, or report its limitation. Atomic FIB replacement alone is insufficient. No unauthorized fallback or promise of transparent TCP migration.
5. Trace tunnel/relay/OS boundaries and return paths, socket protection and binding when applicable, recursion, DNS/IPv6 and unsupported protocols. Distinguish traffic outside the observed pipeline from guarantees within it. Keep cryptography and protocol state in the owning engine.
6. Prove ownership on success, error, drop and cancellation; bound work/queues, wake, drain or discard and release resources. Preserve real packet/stream semantics, MTU, PMTUD, TTL/Hop Limit and offload contracts; no unconditional rewriting or fixed MTU.
7. Establish correct reference behavior before fast path; prove equivalent mandatory policy, cache invalidation and egress checks. Measure performance and stage counters only as needed; use bounded/redacted tracing and authorized captures. Verify actual packet paths including failures and report unverified boundaries.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, tool installation, implementation layers or permissions. Report findings with location, evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| Packet flow contract and architecture | references/packet-flow-architecture.md |
| Ingress, classification and egress gates | references/ingress-egress-pipeline.md |
| Local services and control traffic | references/local-and-control-traffic.md |
| Control plane and data plane | references/control-data-plane.md |
| Routing policy, LPM and next-hop | references/routing-policy-and-fib.md |
| FIB publication and concurrent updates | references/fib-publication-and-consistency.md |
| Flow identity and lifecycle | references/flow-lifecycle.md |
| Route changes and existing flows | references/flow-invalidation.md |
| Tunnel and packet transformations | references/tunnel-encapsulation.md |
| L3 forwarding, NAT and relay | references/l3-forwarding-and-relay.md |
| Loops, leakage and platform boundaries | references/loop-and-leak-prevention.md |
| Packet and state ownership | references/packet-buffer-ownership.md |
| MTU and host/router/relay semantics | references/mtu-and-fragmentation.md |
| Queues, backpressure and shutdown | references/queues-and-backpressure.md |
| Reference path, fast path and performance | references/fast-path-and-performance.md |
| Diagnostics, counters and route explanation | references/diagnostics-and-counters.md |
| Packet-flow diagrams and scenario traces | references/packet-flow-examples.md |
| Testing, critical review and evidence | references/testing-and-review.md |
| Static review fixtures and expected conclusions | references/review-fixtures.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

When independently active, network-bgp owns BGP/RIB and policy protocol details, android-vpn owns platform VPN constraints, ipsec-strongswan/wireguard-go/lwip-expert/gvisor-netstack own their actual engines and buffers, network-dns owns resolver behavior, network-testing owns isolated labs; coordinate with actual language, CGO/NDK, security and observability materials. Only network-core is a hard skill dependency; no rule, OS, protocol or runtime is implied for skill-only use.

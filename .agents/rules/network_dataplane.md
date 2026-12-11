# Network Data Plane rules

Activate only through exact network_dataplane.md Active Rules entry, network-dataplane Active Stack Profiles entry, or enabled Network Data Plane Profile naming the exact pair. File presence is not activation.

## Required skills

- network-dataplane
- network-core

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Reconstruct actual ingress, reverse, local/control, inner/outer and egress packet paths from source/config/tests; distinguish forwarding, local delivery and TCP/UDP relay. For a nontrivial data plane document the contract in existing architecture docs or a scoped authorized document, not during read-only review.
- Specify stage inputs, ownership, trust boundary, validated metadata, actions, next stage, error and re-entry. All applicable session and protection gates must hold for fast/cached paths, local services, control traffic and every egress. Never trust packet labels as authorization.
- Separate control plane RIB/policy from forwarding FIB; make lookup, LPM/priority/next-hop, route sources, bootstrap, default/unsupported/failure behavior explicit. Publish coherent applicable state and reject stale sessions; no BGP best-path or external RPC per packet, no invented route limit or aggregation.
- Define stateless versus flow-based behavior and update/withdraw/peer loss/network change/profile switch semantics. Prove lifetime and consistency of state, flow cache and queued packets; for policy tightening specify enforcement boundary and synchronize final egress. Distinguish application submission from downstream engine/kernel/device queues and physical transmission; prove the claimed cutoff at that boundary, or report its limitation. Atomic FIB replacement alone is insufficient. No unauthorized fallback or promise of transparent TCP migration.
- Trace tunnel/relay/OS boundaries and return paths, socket protection and binding when applicable, recursion, DNS/IPv6 and unsupported protocols. Distinguish traffic outside the observed pipeline from guarantees within it. Keep cryptography and protocol state in the owning engine.
- Prove ownership on success, error, drop and cancellation; bound work/queues, wake, drain or discard and release resources. Preserve real packet/stream semantics, MTU, PMTUD, TTL/Hop Limit and offload contracts; no unconditional rewriting or fixed MTU.
- Establish correct reference behavior before fast path; prove equivalent mandatory policy, cache invalidation and egress checks. Measure performance and stage counters only as needed; use bounded/redacted tracing and authorized captures. Verify actual packet paths including failures and report unverified boundaries.

- Use the relevant network-dataplane references; When independently active, network-bgp owns BGP/RIB and policy protocol details, android-vpn owns platform VPN constraints, ipsec-strongswan/wireguard-go/lwip-expert/gvisor-netstack own their actual engines and buffers, network-dns owns resolver behavior, network-testing owns isolated labs; coordinate with actual language, CGO/NDK, security and observability materials. Only network-core is a hard skill dependency; no rule, OS, protocol or runtime is implied for skill-only use.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

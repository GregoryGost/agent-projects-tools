# Critical review

- [ ] Reconstruct actual ingress, reverse, local/control, inner/outer and egress packet paths from source/config/tests; distinguish forwarding, local delivery and TCP/UDP relay. For a nontrivial data plane document the contract in existing architecture docs or a scoped authorized document, not during read-only review.
- [ ] Specify stage inputs, ownership, trust boundary, validated metadata, actions, next stage, error and re-entry. All applicable session and protection gates must hold for fast/cached paths, local services, control traffic and every egress. Never trust packet labels as authorization.
- [ ] Separate control plane RIB/policy from forwarding FIB; make lookup, LPM/priority/next-hop, route sources, bootstrap, default/unsupported/failure behavior explicit. Publish coherent applicable state and reject stale sessions; no BGP best-path or external RPC per packet, no invented route limit or aggregation.
- [ ] Define stateless versus flow-based behavior and update/withdraw/peer loss/network change/profile switch semantics. Prove lifetime and consistency of state, flow cache and queued packets; for policy tightening specify enforcement boundary and synchronize final egress. Atomic FIB replacement alone is insufficient. No unauthorized fallback or promise of transparent TCP migration.
- [ ] Trace tunnel/relay/OS boundaries and return paths, socket protection and binding when applicable, recursion, DNS/IPv6 and unsupported protocols. Distinguish traffic outside the observed pipeline from guarantees within it. Keep cryptography and protocol state in the owning engine.
- [ ] Prove ownership on success, error, drop and cancellation; bound work/queues, wake, drain or discard and release resources. Preserve real packet/stream semantics, MTU, PMTUD, TTL/Hop Limit and offload contracts; no unconditional rewriting or fixed MTU.
- [ ] Establish correct reference behavior before fast path; prove equivalent mandatory policy, cache invalidation and egress checks. Measure performance and stage counters only as needed; use bounded/redacted tracing and authorized captures. Verify actual packet paths including failures and report unverified boundaries.

- [ ] Read the affected implementation, configuration, callers and tests; distinguish observations from assumptions.
- [ ] Challenge each proposed finding against actual contracts and applicable upstream versions. Identify concrete failing scenarios, not only style preferences.
- [ ] Exercise relevant authorized positive, negative and teardown paths on the final saved snapshot; record command, environment, expected/observed result and unverified checks.
- [ ] No credential or payload disclosure, live network changes, extra tools, or unauthorized expansion of scope.

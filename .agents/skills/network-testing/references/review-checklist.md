# Critical review

- [ ] Derive relevant scenario matrix from actual topology, protocols, address families, policy, failure modes, ownership and performance requirements; separate unit/model, synthetic packet, integration, interoperability and load evidence.
- [ ] Use only project-authorized isolated environment/endpoints and commands; inspect privileges and resource ownership first. Do not modify host routes/firewall, connect production peers, install tools, capture live traffic or emit route announcements without scope authorization.
- [ ] Make labs reproducible with explicit topology, interfaces, routes, versions, seed/impairments, endpoint readiness and expected outcomes. Verify isolation before injecting faults; test both directions and observe relevant egress, not only ping/config state.
- [ ] Exercise applicable malformed/loss/delay/reorder/MTU/NAT/route update/DNS/IPv6/teardown paths; assert no unauthorized fallback and explicit resource cleanup. Bound tests, load, queue/work and retries; preserve project-selected failure policy.
- [ ] Capture and analyze authorized traffic with interface/direction, filter, snaplen, time, drops and offload limitations; redact sensitive traffic. Record performance conditions and metrics with actual baseline; no invented thresholds or proof from one run.
- [ ] Stop only exclusively owned test processes/namespaces/interfaces/qdiscs/captures via verified shutdown on success/error/timeout; recheck resources, preserve shared services. Record exact commands, final snapshot, expected/observed and NOT VERIFIED for missing evidence.

- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.

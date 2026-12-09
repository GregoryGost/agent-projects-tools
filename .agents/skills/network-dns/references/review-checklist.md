# Critical review

- [ ] Identify actual resolver role (stub, forwarder, recursive, authoritative), selected library/version, address families, transports, upstream trust/identity, routing/split-DNS, bootstrap and fallback policy. Do not assume the same requirements apply to all roles.
- [ ] Validate wire data, message/question/response correlation and relevant EDNS/size/transport contracts. Support applicable TCP fallback for truncation and bounded retries; distinguish NXDOMAIN, NODATA, SERVFAIL, timeout and validation failure.
- [ ] Use correct positive and negative TTL/cache keys including relevant resolver policy, class/type/name and validation scope. Apply RFC 9520 resolution-failure caching where applicable, preserve negative semantics and avoid retry storms or stale cross-network/policy leaks.
- [ ] Use authenticated encrypted DNS according to selected DoT/DoH/DoQ profile; verify certificate identity, bootstrap IP/name and actual route without circular resolution. No silent plaintext fallback or bypass of project TLS/security policy.
- [ ] Preserve cancellation, bounded connections/pending queries and resource ownership across upstream changes. miekg/dns Exchange does not automatically retry or switch to TCP on truncation; verify selected API. Do not add resolver/transport dependencies without authorization.
- [ ] Verify actual authorized upstream and DNS egress, IPv4/IPv6/split cases, truncation, failures, negative caching, TLS rejection, bootstrap, policy changes and teardown. No leak-free claim for unobserved app or OS traffic.

- [ ] Where caching/coalescing is selected, verify fresh transaction framing, remaining TTL, no cached OPT or cross-client authentication metadata, compatible validation/DO/CD/ECS/view scope, per-waiter cancellation and HTTP status vs DNS RCODE.
- [ ] Read actual implementation, config, callers and tests; challenge each finding against selected-version upstream contracts.
- [ ] Exercise authorized positive, negative and teardown paths on final saved snapshot; record command, environment, expected/observed result, sensitive-data handling and any unverified check.
- [ ] No credential disclosure, unauthorized network mutation or additional runtime dependency.

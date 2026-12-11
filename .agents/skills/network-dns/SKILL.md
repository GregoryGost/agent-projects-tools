---
name: network-dns
description: "Use for DNS message and resolver semantics, miekg/dns, UDP/TCP, DoH/DoT/DoQ, EDNS, DNSSEC, caching, split DNS, bootstrap and leak prevention."
---

# Network DNS

Own DNS protocol/resolver and DNS policy correctness, independent of language or platform. miekg/dns is an optional Go implementation path, not a required dependency. Not a generic forwarding or TLS implementation.

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply network_dns.md only when independently active. File presence, installation or task mention is not activation.

## Required Dependencies

- network-core
- .agents/rules/network_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering invariants

1. Identify actual resolver role (stub, forwarder, recursive, authoritative), selected library/version, address families, transports, upstream trust/identity, routing/split-DNS, bootstrap and fallback policy. Do not assume the same requirements apply to all roles.
2. Validate wire data, message/question/response correlation and relevant EDNS/size/transport contracts. Support applicable TCP fallback for truncation and bounded retries; distinguish NXDOMAIN, NODATA, SERVFAIL, timeout and validation failure.
3. Use correct positive and negative TTL/cache keys including relevant resolver policy, class/type/name and validation scope. Apply RFC 9520 resolution-failure caching where applicable, preserve negative semantics and avoid retry storms or stale cross-network/policy leaks.
4. Use authenticated encrypted DNS according to selected DoT/DoH/DoQ profile; verify certificate identity, bootstrap IP/name and actual route without circular resolution. No silent plaintext fallback or bypass of project TLS/security policy.
5. Preserve cancellation, bounded connections/pending queries and resource ownership across upstream changes. miekg/dns Exchange does not automatically retry or switch to TCP on truncation; verify selected API. Do not add resolver/transport dependencies without authorization.
6. Verify actual authorized upstream and DNS egress, IPv4/IPv6/split cases, truncation, failures, negative caching, TLS rejection, bootstrap, policy changes and teardown. No leak-free claim for unobserved app or OS traffic.

Load focused references only. Verify disputed and version-specific contracts against primary sources for the actual target. Do not invent policy, installations, layers or permissions. Preserve request routing, architecture/test ownership and validation gates. Report exact evidence, violated invariant, consequence, smallest correction, performed verification and remaining uncertainty. Required but unavailable checks are NOT VERIFIED.

## Reference routing

| Task | Reference |
| --- | --- |
| DNS roles and authority | references/dns-architecture.md |
| DNS wire messages and validation | references/dns-wire-format.md |
| UDP, TCP fallback and EDNS | references/dns-udp-and-tcp.md |
| miekg/dns client and server contracts | references/miekg-dns.md |
| DoH transport | references/dns-over-https.md |
| DoT and authentication profiles | references/dns-over-tls.md |
| DoQ and transport scope | references/dns-over-quic.md |
| Bootstrap and recursion prevention | references/bootstrap-resolution.md |
| Positive, negative and failure caching | references/dns-caching.md |
| Retry policy and DNSSEC | references/resolution-failures.md |
| Split DNS and cache isolation | references/split-dns.md |
| DNS and IPv6 leak prevention | references/dns-leak-prevention.md |
| Resolver lifecycle and resource security | references/resolver-lifecycle-and-security.md |
| DNS diagnostics and acceptance | references/diagnostics.md |
| Primary sources and limitations | references/official-sources.md |
| Critical review | references/review-checklist.md |

## Optional coordination

Coordinate with independently active go-core/go-security/go-testing for miekg/dns implementation, network-dataplane for egress/loop handling, android-vpn for OS routes and system DNS, network-testing for labs and selected HTTP/TLS materials for transport-specific contracts. No Go, VPN or specific DNS transport implied.

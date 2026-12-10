# Network DNS rules

Activate only through exact network_dns.md Active Rules entry, network-dns Active Stack Profiles entry, or enabled Network DNS Profile naming the exact pair. File presence is not activation.

## Required skills

- network-dns
- network-core

Required rules (independently active):
- .agents/rules/network_core.md

Validate the complete transitive dependency closure through material_dependencies.md. Independent skill activation does not activate this rule.

## Engineering constraints

- Identify actual resolver role (stub, forwarder, recursive, authoritative), selected library/version, address families, transports, upstream trust/identity, routing/split-DNS, bootstrap and fallback policy. Do not assume the same requirements apply to all roles.
- Validate wire data, message/question/response correlation and relevant EDNS/size/transport contracts. Support applicable TCP fallback for truncation and bounded retries; distinguish NXDOMAIN, NODATA, SERVFAIL, timeout and validation failure.
- Use correct positive and negative TTL/cache keys including relevant resolver policy, class/type/name and validation scope. Apply RFC 9520 resolution-failure caching where applicable, preserve negative semantics and avoid retry storms or stale cross-network/policy leaks.
- Use authenticated encrypted DNS according to selected DoT/DoH/DoQ profile; verify certificate identity, bootstrap IP/name and actual route without circular resolution. No silent plaintext fallback or bypass of project TLS/security policy.
- Preserve cancellation, bounded connections/pending queries and resource ownership across upstream changes. miekg/dns Exchange does not automatically retry or switch to TCP on truncation; verify selected API. Do not add resolver/transport dependencies without authorization.
- Verify actual authorized upstream and DNS egress, IPv4/IPv6/split cases, truncation, failures, negative caching, TLS rejection, bootstrap, policy changes and teardown. No leak-free claim for unobserved app or OS traffic.

- Use focused network-dns references. Coordinate with independently active go-core/go-security/go-testing for miekg/dns implementation, network-dataplane for egress/loop handling, android-vpn for OS routes and system DNS, network-testing for labs and selected HTTP/TLS materials for transport-specific contracts. No Go, VPN or specific DNS transport implied.
- Preserve request routing, authorized validation and resource cleanup. No implicit activation, live network mutation or tool installation. Report missing required evidence as NOT VERIFIED.

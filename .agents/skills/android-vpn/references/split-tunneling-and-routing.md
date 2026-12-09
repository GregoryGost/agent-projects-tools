# Split tunneling and routing

- Define per-prefix and per-app routing independently, desired include/exclude/default routes, IPv4/IPv6 policy, LAN/private ranges, DNS and bypass. Canonicalize CIDRs, validate overlaps and longest-prefix semantics. Do not assume IPv4-only routes imply safe IPv6 behavior.

- VpnService.Builder.addRoute supports families; excludeRoute(IpPrefix) is API 33+, same-prefix calls override each other and longest matching prefix wins. For older supported APIs derive a tested equivalent inclusion set only when feasible; never silently add default or allow bypass as fallback.

- Use addAllowedApplication or addDisallowedApplication as mutually exclusive lists per builder; package availability and app scope matter. allowFamily may permit fall-through; allowBypass deliberately allows other apps to choose outside networks and must reflect policy.

- Test positive and negative destination/app matrix, overlapping/default prefixes, both families, DNS and network loss; observe actual path from relevant included/excluded apps, not only Builder calls.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/develop/connectivity/vpn

# Routing policy, LPM and next-hop

Define families, route sources, lookup table selection, LPM within the selected table, equal-prefix/source preferences, overrides/exclusions, recursion and next-hop resolution, default and unsupported actions. VPN/DIRECT/DROP/LOCAL are examples, not mandatory enums. A static /16 and dynamic /24 require an explicit policy defining whether policy/table override or LPM takes precedence; equal prefix conflicts need deterministic tie behavior. On withdrawal remove only the withdrawn source/path, recompute surviving candidates. Aggregate only if actions, next hop, policy and more-specific exceptions are equivalent. Do not invent max-prefix or route limits. A route is not permission if VPN AllowedIPs/traffic selectors deny it; reconcile instead of fallback.

Use the actual project contract and version-matched [primary sources](official-sources.md).

# Split DNS and cache isolation

Define suffix matching, longest domain boundary, per-network/upstream routing, search domains and conflict/default behavior; match canonical names by labels, not arbitrary string suffix. Avoid sending internal names to public resolver on failure unless explicitly permitted. Cache views must not mix differing answers or validation policy; invalidate/reconcile on profile changes and DNS server changes. Local DNS proxy ingress and replies still pass applicable policy. Test overlapping suffixes, CNAME chains, IPv6 and negative cases.

Verify the actual selected version and [primary sources](official-sources.md).

# BGP diagnostics and acceptance

Observe sanitized peer state, negotiated families, received/accepted/selected/advertised routes, next-hop and effective FIB separately. Capture authorized traffic only in test environment. Test explicit import/export, same-prefix competing sources, replacement and withdrawal, static alternative, stale timers, IPv6, race and actual packet egress. A session, RIB count or BART lookup unit test alone does not prove traffic policy.

Verify the actual selected version and [primary sources](official-sources.md).

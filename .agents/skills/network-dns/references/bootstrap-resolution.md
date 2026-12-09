# Bootstrap and recursion prevention

Before resolving encrypted DNS endpoint hostname, define trusted bootstrap IP(s), permitted resolver/path or preconfigured mapping, expiration/re-resolution and TLS identity. A resolver cannot depend on itself before reachability exists. For VPN, upstream endpoint may be inside or outside by explicit policy; avoid sending DNS or control traffic through an unauthorized protected direct socket. On unavailable bootstrap do not silently weaken DNS/privacy policy; report unresolved/failed. Test cold start, address change, network loss and certificate mismatch.

Verify the actual selected version and [primary sources](official-sources.md).

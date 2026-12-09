# DNS and IPv6 leak prevention

Identify system DNS, local proxy, app-specific resolvers/DoH, bootstrap and underlying transport; application can only enforce traffic in its actual scope. Test physical and tunnel egress and both IP families with authorized captures; port 53-only monitoring misses encrypted DNS. DNS64/NAT64 may affect AAAA and reachability; don't synthesize or suppress records without actual design and DNSSEC policy. No global interception or leak-free assertion beyond observed scope. Fail according to declared fallback policy, not availability alone.

Verify the actual selected version and [primary sources](official-sources.md).

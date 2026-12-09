# DNS roles and authority

Distinguish authoritative answers, recursive resolver, forwarder and stub. Define recursion availability, upstream trust, zone/policy and whether validation/caching is owned or delegated. Do not accidentally expose an open recursive service or assume every stub implements DNSSEC. Identify search domains, absolute names, class and record types including A/AAAA/CNAME, SRV and HTTPS/SVCB only as needed. CNAME resolution and response authority need bounded recursion and loop handling.

Verify the actual selected version and [primary sources](official-sources.md).

# Positive, negative and failure caching

Honor RRset TTL and elapsed time, decrement served TTL and avoid caching expired data except explicitly supported serve-stale policy. Key by normalized name/type/class and relevant resolver/split-view/validation context; scope by upstream/network when semantics differ. NXDOMAIN differs from NODATA, and negative TTL follows SOA rules in RFC 2308. RFC 9520 updates failure caching: applicable resolvers cache resolution failures at least 1s and no longer than 5 min, including specified DNSSEC failures. Do not turn temporary failure into NXDOMAIN; distinguish per-server retry from final resolution failure. Bound memory, coalesce concurrent requests and test expiry/negative cases.

Verify the actual selected version and [primary sources](official-sources.md).

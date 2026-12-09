# Retry policy and DNSSEC

Separate transport timeout, malformed response, TC, REFUSED, SERVFAIL, NXDOMAIN/NODATA and DNSSEC bogus/indeterminate states. Use bounded attempts, alternate upstream only if allowed, and cache applicable failures to suppress storms. DNSSEC validates origin/integrity of DNS data, not transport confidentiality; verify trust anchor, time and validation responsibility if implemented. Do not assert validation from AD bit received over untrusted transport; do not bypass bogus signatures to obtain an answer. Handle CNAME/delegation loops and partial failures.

Verify the actual selected version and [primary sources](official-sources.md).

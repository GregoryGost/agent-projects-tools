# DNS diagnostics and acceptance

Record sanitized query type/class, selected resolver/path, response RCODE/TC, validation status, cache hit/remaining TTL, latency and error cause. Observe actual approved egress and peer TLS identity rather than client configuration only. Exercise valid/negative/truncated responses, timeout, DNSSEC failure, TLS invalid cert, bootstrap recursion, profile changes, IPv4/IPv6 and concurrent shutdown. Missing external observation is NOT VERIFIED, not proof of no leaks.

Verify the actual selected version and [primary sources](official-sources.md).

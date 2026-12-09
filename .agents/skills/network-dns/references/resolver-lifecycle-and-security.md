# Resolver lifecycle and resource security

Own client/connection/server/pending-query maps, cancellation, retries, TTL timers and coalesced work. Close response bodies/connections and stop servers per API; reject stale responses after policy/network/session change. Bound message sizes, concurrency and cache, restrict recursion and rate limit amplification according to threat model. Do not log full query histories, credentials or sensitive answers by default. Test shutdown under load and resource baseline.

Verify the actual selected version and [primary sources](official-sources.md).

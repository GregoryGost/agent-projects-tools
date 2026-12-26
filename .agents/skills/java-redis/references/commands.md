# Atomicity, expiry and cluster behavior

Use a single atomic operation for value and expiry where possible. Check expiry units and overwrite behavior. Pipelining reduces round trips without making updates atomic. Check MULTI/EXEC errors and WATCH retries against the actual invariant. Server-side code needs a bounded execution cost.

In Cluster verify hash slot compatibility for every multi-key operation. Avoid hot tags. Bound cursor scans and tolerate duplicates during changes. Test TTL, eviction, stale replicas and failover against the required consistency contract.

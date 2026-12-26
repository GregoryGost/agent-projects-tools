# Redis cache and invalidation

For Spring Data Redis 4.1 check defaults explicitly. RedisCacheConfiguration defaults to eternal entries and JDK value serialization. Choose a trusted, versioned codec and retention policy. The default writer's batch clearing strategy uses KEYS and DEL. For the Spring Data Redis SCAN batch strategy, Lettuce supports clustered and standalone deployments. Jedis supports this strategy only outside Cluster.

## When a write becomes visible

With Spring Data Redis 4.1 and a reactive-capable connection factory such as LettuceConnectionFactory, RedisCache defaults to asynchronous writes for `put`, `evict` and `clear`. Even a same-thread read can see an old value after return. Exercise a failed write and check the asynchronous error path through CacheErrorHandler. A try/catch around the initiating call can miss that failure.

If the contract requires Redis confirmation, evaluate the writer's `immediateWrites()` option only on threads that can block. A transaction-aware cache can still defer mutations until commit. Check the actual operation as well. `evictIfPresent` and `invalidate` wait for completion independently of the write mode.

In an isolated fixture delay Redis, evict a known value and read immediately and after completion. Repeat across commit and rollback. Even a confirmed eviction can race with a stale refill or a lagging replica. Where freshness is required, use generation checks or a validated consistency protocol. Bound bypass traffic during an outage.

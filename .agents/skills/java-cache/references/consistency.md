# Redis cache and invalidation

For Spring Data Redis 4.1 check defaults explicitly. RedisCacheConfiguration defaults to eternal entries and JDK value serialization. Choose a trusted, versioned codec and retention policy. The default writer's batch clearing strategy uses KEYS and DEL. Verify SCAN support for the driver and topology, including Jedis limitations in Cluster.

Tie invalidation to committed writes and consider stale refills, external writers and missed notifications. Check transaction-aware behavior and any asynchronous store path supported by the selected driver. For a required freshness guarantee use generation checks or a validated consistency protocol. Bound bypass traffic during an outage.

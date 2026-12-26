# Clients and pools

When using Spring Boot 4.1, the Redis starter brings Lettuce by default. Adding a Jedis dependency alone is insufficient evidence of the selected client. Check the resolved graph, `spring.data.redis.client-type`, user-defined factories and the factory actually injected into each template and cache manager. Verify reactive support before switching. Adding Jedis to a blocking path must not silently break a reactive consumer.

For Boot-managed pools check whether pooling is enabled for the actual topology. The 4.1 defaults for `spring.data.redis.jedis.pool.max-wait` and `spring.data.redis.lettuce.pool.max-wait` are negative, which can allow indefinite waits. Set a finite acquisition budget for bounded request paths and verify it under pool exhaustion. A limit on active connections cannot bound the number of waiting callers.

Identify the concrete Jedis API and version. Do not share a borrowed stateful connection between threads. Return it via its supported close contract. Distinguish pooled facades, dedicated blocking or Pub/Sub connections and multiplexed Lettuce access. Check driver support before requiring a reactive adapter.

Bound pool wait, command and connection establishment. Separate long blocking commands from unrelated traffic. Test reconnection and topology refresh on the actual deployment. A socket timeout after sending a command leaves its outcome unknown.

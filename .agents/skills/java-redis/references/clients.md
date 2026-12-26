# Clients and pools

Identify the concrete Jedis API and version. Do not share a borrowed stateful connection between threads. Return it via its supported close contract. Distinguish pooled facades, dedicated blocking or Pub/Sub connections and multiplexed Lettuce access. Check driver support before requiring a reactive adapter.

Bound pool wait, command and connection establishment. Separate long blocking commands from unrelated traffic. Test reconnection and topology refresh on the actual deployment. A socket timeout after sending a command leaves its outcome unknown.

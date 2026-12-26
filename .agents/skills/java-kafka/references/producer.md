# Producer and transaction boundaries

Reuse the thread-safe producer according to ownership. Bound serialization, buffer pressure, blocking, delivery timeout and callback work. Check acknowledgements, idempotence, in-flight limits, retry policy and broker replication together. Observe asynchronous send failures, including final sends during shutdown.

A stable partition key does not freeze partition assignment across partition count changes. For Kafka-to-Kafka transactions check transactional IDs, fencing, offset inclusion and `read_committed` downstream. Producer deduplication does not cover an application issuing a new logical send after restart.

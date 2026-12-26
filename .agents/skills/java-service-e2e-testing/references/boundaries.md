# Independent evidence

For HTTP use the bound test port and production serialization, authentication and filters. For a worker use a test topic or subject, independent reader and correlated durable state. An accepted response, log line or acknowledged publish is insufficient proof of downstream completion.

Use independent database connections after commit. Observe Redis invalidation, Kafka offsets, JetStream consumer state or S3 object metadata only when part of the contract. Keep a bounded observation window for late duplicates. Record what the window cannot establish.

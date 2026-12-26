# Java Kafka rules

Select through `java_kafka.md` in Active Rules, `java-kafka` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Kafka Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_kafka.md + java-kafka` pair even with list or stack selection.

## Required skills

- `java-kafka`
- `java-messaging`
- `.agents/rules/java_messaging.md`

## Engineering constraints

- Confine KafkaConsumer operations to the owning thread except documented thread-safe signals. Keep polling within the selected group protocol budget.
- Commit only the safe next position per partition. Prevent late worker completions from advancing revoked assignments.
- State the precise scope of producer idempotence and Kafka transactions. External state requires its own consistency protocol.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

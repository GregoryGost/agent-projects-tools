# Spring Kafka rules

Select through `spring_kafka.md` in Active Rules, `spring-kafka` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Kafka Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_kafka.md + spring-kafka` pair even with list or stack selection.

## Required skills

- `spring-kafka`
- `java-kafka`
- `.agents/rules/java_kafka.md`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Establish the actual container acknowledgement and transaction semantics. Do not mix independent offset management with container-managed progress.
- Choose a supported retry topology. Preserve ordering, delivery limits and recovery evidence across source, retry and dead-letter topics.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

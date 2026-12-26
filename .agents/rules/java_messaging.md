# Java Messaging rules

Select through `java_messaging.md` in Active Rules, `java-messaging` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Messaging Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_messaging.md + java-messaging` pair even with list or stack selection.

## Required skills

- `java-messaging`
- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Engineering constraints

- Acknowledge successful consumption only after the promised effect or durable handoff is committed. Never equate a broker acknowledgement with an external business commit.
- Use a stable operation identity across retries. Make duplicate detection atomic with local effects or supply an equivalent proven protocol.
- Bound pending messages, retained bytes, delivery attempts and retry age. Define explicit recovery from exhausted or invalid deliveries.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

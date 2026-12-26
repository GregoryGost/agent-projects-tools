# Java NATS and JetStream rules

Select through `java_nats_jetstream.md` in Active Rules, `java-nats-jetstream` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java NATS and JetStream Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_nats_jetstream.md + java-nats-jetstream` pair even with list or stack selection.

## Required skills

- `java-nats-jetstream`
- `java-messaging`
- `.agents/rules/java_messaging.md`

## Engineering constraints

- Distinguish Core NATS delivery, JetStream publish acknowledgement and successful business processing. Verify the selected retention and consumer contract.
- Bound outstanding fetches, bytes and unacknowledged work. Avoid immediate negative acknowledgement loops.
- Treat MaxDeliver exhaustion as a recovery event. Verify an explicit durable quarantine or reconciliation path where required.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

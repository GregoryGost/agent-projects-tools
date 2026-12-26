# Java Vert.x rules

Select through `java_vertx.md` in Active Rules, `java-vertx` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Vert.x Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_vertx.md + java-vertx` pair even with list or stack selection.

## Required skills

- `java-vertx`
- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Engineering constraints

- Preserve context affinity and keep event loops free of blocking work. Bound worker queues and in-flight requests.
- Distinguish an event bus send from durable processing. Account for timeouts, sender cancellation and late replies.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

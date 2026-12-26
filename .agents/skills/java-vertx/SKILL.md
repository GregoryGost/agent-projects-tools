---
name: java-vertx
description: "Use for Vert.x contexts and asynchronous I/O, event loops, workers, streams and lifecycle."
---

# Java Vert.x

Check the Java Vert.x Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_vertx.md + java-vertx` pair even with list or stack selection. Apply `java_vertx.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Workflow

1. Map each handler, context and blocking operation. Identify the owner of the Vertx instance, deployables and clients.
2. Compose futures with explicit failure paths. Provide flow control and a terminal outcome for each accepted operation.
3. Test slow consumers, failed deployment, timeout and undeployment. Verify client, timer and handler cleanup.

## Focused references

- [Contexts and workers](references/contexts.md)
- [Streams, messages and codecs](references/streams.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Queue two blocking calls on the same context. Verify any ordering or concurrency assumptions.
- Run an actual JSON codec round trip with the packaged dependencies.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-netty`, `java-data-contracts`, `java-observability` only for matching tasks when independently enabled and dependency-valid.

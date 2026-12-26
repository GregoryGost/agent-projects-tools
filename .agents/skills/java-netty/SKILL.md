---
name: java-netty
description: "Use for Netty pipelines and buffer ownership, framing, backpressure and event-loop lifecycle."
---

# Java Netty

Check the Java Netty Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_netty.md + java-netty` pair even with list or stack selection. Apply `java_netty.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Workflow

1. Trace channel initialization, inbound and outbound handler order, framing and exception paths.
2. Locate allocation, retain, transfer and release for each buffer. Define pressure response and downstream completion handling.
3. Exercise fragmented and coalesced frames, invalid lengths, slow peers, failed writes and shutdown with appropriate leak checks.

## Focused references

- [Reference counts](references/buffers.md)
- [Framing and flow control](references/pipeline.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Reject worker submission after taking a retained slice. Check release on the rejection and success paths.
- Hold a peer unreadable. Verify a finite buffered byte count and deterministic channel closure.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-vertx`, `java-http-client`, `spring-webflux` only for matching tasks when independently enabled and dependency-valid.

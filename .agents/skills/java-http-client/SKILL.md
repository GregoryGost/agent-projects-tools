---
name: java-http-client
description: "Use for Java HTTP clients and connection pools, WebClient, RestClient, OkHttp and JDK HttpClient."
---

# Java HTTP Client

Check the Java HTTP Client Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_http_client.md + java-http-client` pair even with list or stack selection. Apply `java_http_client.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Select a blocking or asynchronous API matching its caller and approved libraries. Trace the resolved request factory or connector.
2. Inspect client reuse, pool queues, TLS, proxy and timeout semantics under load. Define behavior for redirects, partial reads and cancellation.
3. Exercise slow headers, a stalled body, a truncated response and an ambiguous write against an isolated endpoint. Check pool recovery.

## Focused references

- [Choosing and verifying a client](references/selection.md)
- [Deadlines, bodies and shutdown](references/lifecycle.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Add a transitive transport to a test fixture. Verify whether Boot changes the selected factory.
- Return repeated error bodies larger than the normal success payload and check connection and memory limits.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-concurrency`, `java-resilience`, `java-security`, `java-netty`, `spring-boot` only for matching tasks when independently enabled and dependency-valid.

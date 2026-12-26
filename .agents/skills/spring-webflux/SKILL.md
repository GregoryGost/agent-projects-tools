---
name: spring-webflux
description: "Use for Spring WebFlux and Reactor pipelines, demand, cancellation and DataBuffer ownership."
---

# Spring WebFlux

Check the Spring WebFlux Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_webflux.md + spring-webflux` pair even with list or stack selection. Apply `spring_webflux.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `spring-framework`
- `.agents/rules/spring_framework.md`
- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Workflow

1. Trace subscription, demand, thread switches, context and resource ownership through all operators.
2. Choose ordering and concurrency deliberately. Isolate unavoidable synchronous work behind bounded admission and a supported scheduler.
3. Use StepVerifier and WebTestClient plus an actual server where needed. Check slow demand, errors, client cancellation and memory recovery.

## Focused references

- [Demand and scheduler boundaries](references/reactor.md)
- [Buffers and streaming](references/buffers.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Cancel after one element with prefetched buffers pending. Check resource release without double-free.
- Stall a blocking dependency and verify unrelated requests still progress within the defined budget.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-http-client`, `java-netty`, `spring-security`, `spring-boot-testing` only for matching tasks when independently enabled and dependency-valid.

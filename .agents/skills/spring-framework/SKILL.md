---
name: spring-framework
description: "Use for Spring Framework 7 container and transactions, proxies, events and asynchronous execution."
---

# Spring Framework

Check the Spring Framework Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_framework.md + spring-framework` pair even with list or stack selection. Apply `spring_framework.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Trace construction, qualifiers, scopes, lifecycle and the actual invocation path including proxy type and ordering.
2. Map each transaction to a resource, rollback policy and caller. Check new connections and executor capacity under concurrency.
3. Invoke the managed bean through the production path. Exercise rollback, asynchronous failure and shutdown.

## Focused references

- [Container and proxy boundaries](references/container.md)
- [Transaction and event semantics](references/transactions.md)
- [Async methods and lifecycle](references/async.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Call an annotated method through self-invocation and through a managed collaborator. Check which advice ran.
- Simulate a failure after database commit but before event handling. Verify the declared recovery guarantee.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot`, `java-concurrency`, `spring-jdbc`, `spring-webflux`, `java-resilience` only for matching tasks when independently enabled and dependency-valid.

---
name: java-testing
description: "Use for JUnit Jupiter 6 and Java test design, Mockito, AssertJ, Instancio and Testcontainers."
---

# Java Testing

Check the Java Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_testing.md + java-testing` pair even with list or stack selection. Apply `java_testing.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Map the risk to a unit, integration, contract or stress test. Record a falsifying case.
2. Use the selected platform and actual classpath. Exercise production mapping, transaction or concurrency boundaries where a mock would hide the failure.
3. Reproduce a failure independently and under the configured ordering and parallelism. Check skipped tests and teardown.

## Focused references

- [Jupiter, assertions and generated fixtures](references/jupiter.md)
- [Containers and concurrency](references/isolation.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Run a focused method and confirm the engine executed it. Reproduce a generated failing input with the recorded seed and generator version.
- Use coordination primitives and a timeout to force a race without sleeps.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-service-e2e-testing`, `spring-boot-testing`, `java-concurrency` only for matching tasks when independently enabled and dependency-valid.

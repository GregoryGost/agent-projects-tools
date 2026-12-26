---
name: spring-boot-testing
description: "Use for Spring Boot 4.1 test slices and full contexts, service connections and container lifetime."
---

# Spring Boot Testing

Check the Spring Boot Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_boot_testing.md + spring-boot-testing` pair even with list or stack selection. Apply `spring_boot_testing.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `spring-boot`
- `.agents/rules/spring_boot.md`
- `java-testing`
- `.agents/rules/java_testing.md`

## Workflow

1. Determine whether a unit, focused slice, auto-configuration runner or full server is necessary. Check the Boot 4 test module and imports.
2. Configure only the required overrides and connections. Verify the engine, filter chain and context contents.
3. Exercise success and failure with independent state inspection and a second run under context reuse.

## Focused references

- [Context selection](references/slices.md)
- [Connections and persistence](references/containers.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Force a constraint failure with flush and test commit-only behavior separately.
- Run two classes sharing a cached context. Ensure connections never point at a stopped container.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-service-e2e-testing`, `spring-security`, `spring-data-jpa` only for matching tasks when independently enabled and dependency-valid.

---
name: spring-boot
description: "Use for Spring Boot 4.1.x application design, configuration properties, auto-configuration and lifecycle."
---

# Spring Boot

Check the Spring Boot Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_boot.md + spring-boot` pair even with list or stack selection. Apply `spring_boot.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Inspect the resolved BOM, plugin, active profiles and actual application type. Check condition outcomes before changing dependencies.
2. Trace configuration from origin to typed values. Check validation, bean backoff and lifecycle ownership.
3. Start a minimal context and the packaged application where required. Verify missing dependencies, invalid settings, overload and termination.

## Focused references

- [Boot 4.1 dependency boundaries](references/baseline.md)
- [Custom starters and backoff](references/autoconfiguration.md)
- [Typed configuration](references/properties.md)
- [Task execution and shutdown](references/execution.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Supply a user bean and hide an optional library. Verify auto-configuration backs off without linkage errors.
- Enable the configured virtual thread path under saturation and measure submitter blocking or refusal.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot-testing`, `java-gradle`, `java-config`, `java-observability`, `java-concurrency` only for matching tasks when independently enabled and dependency-valid.

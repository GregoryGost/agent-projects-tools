---
name: java-observability
description: "Use for Java service telemetry and operational probes, Micrometer, Actuator, Prometheus, SLF4J, Logback, Loki and GELF."
---

# Java Observability

Check the Java Observability Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_observability.md + java-observability` pair even with list or stack selection. Apply `java_observability.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Trace one operation across logs, metrics and spans. Identify existing instrumentation and gaps before adding new instruments.
2. Choose bounded tags, meaningful units and stable route templates. Verify export, context propagation and sensitive-field handling.
3. Exercise a failed dependency, saturated queue, exporter outage and restart. Inspect emitted records and effective access from the deployment boundary.

## Focused references

- [Micrometer, Actuator and Prometheus](references/metrics.md)
- [Logging and tracing](references/logging.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Send distinct IDs through one route and verify bounded series and stream counts.
- Reuse an executor thread for a different tenant and verify no MDC or tracing contamination.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot`, `java-concurrency`, `java-security`, `jvm-diagnostics` only for matching tasks when independently enabled and dependency-valid.

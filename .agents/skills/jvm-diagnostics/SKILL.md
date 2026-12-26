---
name: jvm-diagnostics
description: "Use for JVM profiling and production diagnostics, JFR, memory, GC, startup and JMH."
---

# JVM Diagnostics

Check the JVM Diagnostics Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `jvm_diagnostics.md + jvm-diagnostics` pair even with list or stack selection. Apply `jvm_diagnostics.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

No required material dependencies.

## Workflow

1. Define one symptom and measurement window. Correlate service load, JVM flags, CPU throttling, GC and dependency latency.
2. Start with existing evidence. Choose the lowest-impact approved observation that distinguishes the leading explanations.
3. Change one variable in a representative fixture, repeat and record uncertainty, overhead and cleanup.

## Focused references

- [JFR, threads and memory](references/recordings.md)
- [Throughput, GC and startup](references/measurement.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- For rising RSS with a stable live heap compare direct memory, thread counts, native allocations and container accounting before tuning GC.
- For startup compare time to readiness and first useful request with fresh and reused caches.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-concurrency`, `java-quality`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.

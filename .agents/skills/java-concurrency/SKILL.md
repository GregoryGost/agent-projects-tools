---
name: java-concurrency
description: "Use for Java concurrency and bounded admission, virtual threads, ExecutorService and asynchronous completion."
---

# Java Concurrency

Check the Java Concurrency Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_concurrency.md + java-concurrency` pair even with list or stack selection. Apply `java_concurrency.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Draw the submitter, queue, worker, remote resource and completion path. Locate acquisition and release points.
2. Choose isolation and admission before retaining work. Size CPU work against effective cores and blocking work against downstream capacity.
3. Inject saturation, interrupted waits, failed submission and shutdown races. Measure queue age, retained bytes, completion, rejection and resource recovery.

## Focused references

- [Publication and queue topology](references/jmm.md)
- [Platform workers and overload](references/executors.md)
- [Virtual threads and resource limits](references/virtual-threads.md)
- [Completion, context and shutdown](references/completion.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Hold every downstream permit, then flood submissions. Prove a finite waiter count and prompt refusal or backpressure.
- Cancel a queued task before its body starts. Prove exactly one permit release even if no task finally block runs.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-testing`, `jvm-diagnostics`, `java-messaging`, `java-resilience` only for matching tasks when independently enabled and dependency-valid.

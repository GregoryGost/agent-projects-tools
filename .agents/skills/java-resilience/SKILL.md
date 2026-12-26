---
name: java-resilience
description: "Use for Java fault tolerance and retry budgets, SmallRye Fault Tolerance, circuit breakers and bulkheads."
---

# Java Resilience

Check the Java Resilience Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_resilience.md + java-resilience` pair even with list or stack selection. Apply `java_resilience.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Inventory retries in the caller, framework, driver, SDK, broker and infrastructure. Compute the maximum work from one original request.
2. Define transient, permanent and ambiguous failures. Decide which attempts share a transaction, breaker state, idempotency key and deadline.
3. Use controlled faults and a clock where possible. Measure attempts, concurrent work, breaker transitions, cancellation and recovery.

## Focused references

- [Failure classification and deadlines](references/budgets.md)
- [SmallRye and Spring](references/libraries.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Two layers each allow three total attempts. Check for nine remote calls and remove accidental multiplication.
- Let timed-out work continue running. Ensure the bulkhead cannot admit unlimited replacement calls.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-concurrency`, `java-http-client`, `java-messaging`, `java-observability` only for matching tasks when independently enabled and dependency-valid.

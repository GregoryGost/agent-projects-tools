---
name: java-service-e2e-testing
description: "Use for End-to-end Java service and worker tests, recovery, isolation and cleanup."
---

# Java Service E2E Testing

Check the Java Service E2E Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_service_e2e_testing.md + java-service-e2e-testing` pair even with list or stack selection. Apply `java_service_e2e_testing.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-testing`
- `.agents/rules/java_testing.md`

## Workflow

1. Map the initiating HTTP call or message to expected state and downstream events. Establish a unique correlation key and baseline.
2. Start the approved artifact with isolated infrastructure, await real readiness and submit the input. Poll the observable outcome against a deadline.
3. Exercise one relevant recovery point in the authorized fixture. Verify cardinality, duplicate handling, restart behavior and teardown even after failure.

## Focused references

- [Independent evidence](references/boundaries.md)
- [Recovery and teardown](references/recovery.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- In a disposable worker test, stop after commit before acknowledgment. Verify replay leaves exactly one business effect and a progressing consumer.
- Fail fixture setup midway and verify no owned processes, containers or credentials remain.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot-testing`, `java-messaging`, `java-s3`, `java-sql`, `java-redis` only for matching tasks when independently enabled and dependency-valid.

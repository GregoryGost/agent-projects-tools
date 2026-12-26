---
name: java-cache
description: "Use for Java caching and consistency boundaries, Spring Cache, Caffeine and Redis cache providers."
---

# Java Cache

Check the Java Cache Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_cache.md + java-cache` pair even with list or stack selection. Apply `java_cache.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Identify the expensive operation, measured reuse, change frequency and consistency requirement. Select local or shared storage accordingly.
2. Trace cache hit, miss, load, concurrent writes, rollback, expiry and unavailable provider. Name the invalidation owner.
3. Test stale fill racing with invalidation, tenant separation, hot-key load and degraded operation.

## Focused references

- [Provider selection and capacity](references/providers.md)
- [Redis cache and invalidation](references/consistency.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Pause a loader after reading old data, commit and invalidate, then resume it. Check the stale result cannot outlive the stated budget.
- Add both Redis and Caffeine to a fixture and inspect the manager selected at runtime.
- Delay Redis invalidation and test the next lookup. Force a failed write and verify who observes the failure.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-redis`, `spring-boot`, `spring-framework`, `java-observability` only for matching tasks when independently enabled and dependency-valid.

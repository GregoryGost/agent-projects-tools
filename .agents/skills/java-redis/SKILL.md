---
name: java-redis
description: "Use for Java Redis clients and Redis data access, Jedis, Lettuce, topology and failure semantics."
---

# Java Redis

Check the Java Redis Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_redis.md + java-redis` pair even with list or stack selection. Apply `java_redis.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Identify standalone, Sentinel or Cluster topology, client mode and actual serializer. Trace key generation and routing.
2. Review connection borrowing, timeout behavior and the server-side command sequence, including any crash window.
3. Test wrong type, expiry, concurrent writers, disconnect after send and pool exhaustion in a dedicated namespace.

## Focused references

- [Clients and pools](references/clients.md)
- [Atomicity, expiry and cluster behavior](references/commands.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Lose the reply to a counter increment and ensure a retry cannot increment twice silently.
- Check multi-key behavior across cluster slots and confirm cleanup touches only owned keys.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-cache`, `java-concurrency`, `java-resilience` only for matching tasks when independently enabled and dependency-valid.

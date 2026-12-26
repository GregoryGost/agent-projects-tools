---
name: java-config
description: "Use for MicroProfile Config and SmallRye Config, mappings, property precedence and lifecycle."
---

# Java Configuration

Check the Java Configuration Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_config.md + java-config` pair even with list or stack selection. Apply `java_config.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Inventory property sources, ordinals, profiles, custom converters and registration paths. Trace a conflicting value to its effective source.
2. Model required, optional, empty, default and invalid values. Decide whether each value is captured once or retrieved dynamically.
3. Test a collision, invalid override, missing key and update while the service is running. Verify cleanup of custom sources.

## Focused references

- [Sources and overrides](references/precedence.md)
- [Mapping and refresh](references/mapping.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Provide the same key via a lower and higher ordinal with the latter empty. Verify whether the lower value survives.
- Change a source after injection. Check the actual mapping and provider refresh behavior.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-boot`, `java-data-contracts`, `java-security` only for matching tasks when independently enabled and dependency-valid.

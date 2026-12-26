---
name: java-library-api
description: "Use for Java library compatibility and SPI design, JPMS, ServiceLoader and downstream linkage."
---

# Java Library API

Check the Java Library API Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_library_api.md + java-library-api` pair even with list or stack selection. Apply `java_library_api.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Inventory public and protected types, signatures, generated APIs, resources, serialization and provider discovery.
2. Compare old and candidate artifacts with approved tools and inspect overloads, constants, exceptions and semantic changes manually.
3. Run a consumer compiled against the old API with the new artifact. Recompile that consumer separately and exercise the real classpath or module path.

## Focused references

- [Compatibility dimensions](references/compatibility.md)
- [Service providers and modules](references/spi.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Add a method to an SPI in a fixture and run an old provider. Check dispatch and defaults.
- Change a record component and check existing binary callers and stored payloads.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `gradle-publishing`, `jvm-proguard`, `java-testing` only for matching tasks when independently enabled and dependency-valid.

---
name: gradle-publishing
description: "Use for Gradle Maven Publish and platform BOMs, dependency exposure and reproducible artifacts."
---

# Gradle Publishing

Check the Gradle Publishing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `gradle_publishing.md + gradle-publishing` pair even with list or stack selection. Apply `gradle_publishing.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `gradle-core`
- `.agents/rules/gradle_core.md`

## Workflow

1. Resolve coordinates, component variants, dependency scope, artifacts and target repository. Trace what downstream users receive.
2. Inspect generated publication metadata and compare archive contents and provenance with the approved release contract.
3. Use independent Gradle and Maven consumers where supported, without project substitution, local overrides or an existing cached release.

## Focused references

- [Components and dependency exposure](references/metadata.md)
- [Reproducible consumption](references/release.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Compile a consumer referencing an API type from a dependency. Run with only the published runtime graph.
- Import the published BOM in a clean fixture and check actual selected versions, including an override.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-gradle`, `java-library-api`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.

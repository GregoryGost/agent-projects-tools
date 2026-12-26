---
name: gradle-core
description: "Use for Gradle Wrapper and dependency resolution, Groovy and Kotlin DSL, catalogs, BOMs and build logic."
---

# Gradle Core

Check the Gradle Core Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `gradle_core.md + gradle-core` pair even with list or stack selection. Apply `gradle_core.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

No required material dependencies.

## Workflow

1. Identify build roots, settings, plugin and dependency repositories, Wrapper distribution and integrity evidence. Match the selected manual.
2. Inspect build logic, catalogs, enforced constraints, imported platforms, substitutions and locks. Explain the winning version for each changed component.
3. Run approved diagnostic and build tasks for the affected configurations. Inspect cache reuse, lockfile changes and verification results independently.

## Focused references

- [Gradle 9, Wrapper and Groovy DSL](references/wrapper-and-dsl.md)
- [Version authority and diagnostics](references/versions.md)
- [Build logic verification](references/testkit.md)
- [Version catalogs and BOMs](references/version-catalogs-and-bom.md)
- [Dependency resolution and repositories](references/dependency-resolution.md)
- [Dependency locking](references/dependency-locking.md)
- [Dependency verification](references/dependency-verification.md)
- [Convention plugins and build logic](references/convention-plugins.md)
- [Build performance and caching](references/build-performance-and-caching.md)
- [Gradle Kotlin DSL](references/gradle-kotlin-dsl.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Compare the same coordinate on runtime and test classpaths. Explain any divergence with the actual selection reason.
- Exercise a convention plugin in a representative consumer build, including the second configuration-cache run when required.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `android-gradle`, `java-gradle`, `gradle-publishing`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.

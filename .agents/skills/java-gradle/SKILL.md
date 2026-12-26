---
name: java-gradle
description: "Use for Java Gradle builds and annotation processing, toolchains, Groovy DSL and Spring Boot packaging."
---

# Java Gradle

Check the Java Gradle Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_gradle.md + java-gradle` pair even with list or stack selection. Apply `java_gradle.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`
- `gradle-core`
- `.agents/rules/gradle_core.md`

## Workflow

1. Map the Java, Java Library, platform and Boot plugin roles per module. Match the Boot plugin and Wrapper compatibility matrix.
2. Trace each source set from inputs through javac and processors to classes consumed by tests and distribution.
3. Check a clean fixture and an incremental change, including removals. Inspect resulting classes, test counts, variants and runtime dependencies.

## Focused references

- [Compilation and runtime matrix](references/toolchains.md)
- [Lombok, MapStruct and Ebean](references/processors.md)
- [Task inputs and packaging](references/packaging.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Build a 21-targeted library with a 25 compiler. Test a 21 consumer for metadata rejection as well as linkage.
- Rename a mapped property and ensure generated mappers and enhanced classes are refreshed.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-25`, `java-testing`, `java-quality`, `gradle-publishing`, `spring-boot`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.

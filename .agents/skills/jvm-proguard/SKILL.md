---
name: jvm-proguard
description: "Use for ProGuard shrinking and obfuscation on the JVM, Gradle integration, keep rules and ReTrace."
---

# JVM ProGuard

Check the JVM ProGuard Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `jvm_proguard.md + jvm-proguard` pair even with list or stack selection. Apply `jvm_proguard.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

No required material dependencies.

## Workflow

1. Capture the working untransformed baseline, exact runtime and packaging layout. Classify program and library inputs and dynamic contracts.
2. Isolate shrinking, optimization and renaming effects. Inspect seeds, usage, effective configuration and diagnostics. Narrow rules with a reproducing fixture.
3. Reassemble through the owning packaging task. Launch the release artifact, run downstream and reflection tests, then retrace a known failure with its own mapping.

## Focused references

- [Inputs and version support](references/configuration.md)
- [Shrinking](references/shrinking.md)
- [Optimization](references/optimization.md)
- [Obfuscation](references/obfuscation.md)
- [Keep rule semantics](references/keep-rules.md)
- [Gradle integration](references/gradle-integration.md)
- [Spring Boot executable archives](references/spring-boot.md)
- [Reflection and annotations](references/reflection-and-annotations.md)
- [Serialization and records](references/serialization.md)
- [ORM and database access](references/orm-and-databases.md)
- [Published library ABI](references/library-compatibility.md)
- [Kotlin consumers](references/kotlin-metadata.md)
- [ServiceLoader and resources](references/service-loader-and-resources.md)
- [Mapping and ReTrace](references/mapping-and-retrace.md)
- [Release validation](references/release-validation.md)
- [Troubleshooting](references/troubleshooting.md)
- [Review checklist](references/review-checklist.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Load a provider and a configuration-bound object using only the final JAR. Verify no untransformed classes mask omissions.
- Check the released API from an old binary and retrace a controlled failure without exposing the mapping.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `gradle-core`, `java-gradle`, `java-library-api`, `spring-boot`, `java-data-contracts`, `java-ebean`, `jvm-diagnostics` only for matching tasks when independently enabled and dependency-valid.

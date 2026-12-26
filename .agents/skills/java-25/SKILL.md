---
name: java-25
description: "Use for Java 25 migrations and Java 21 compatibility, release flags and preview boundaries."
---

# Java 25

Check the Java 25 Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_25.md + java-25` pair even with list or stack selection. Apply `java_25.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Inventory build JVM, toolchain, generated code, agents, bytecode tools, deployment images and metadata.
2. Select a single compatible release or an explicitly separate 25 target. Check the packaged artifact, downstream resolution and startup on each declared runtime.
3. Classify removed APIs, module access, native libraries and warnings by owner. Prefer supported replacements over permanent broad VM flags.

## Focused references

- [Release and consumer matrix](references/release-matrix.md)
- [Final and preview APIs](references/features.md)
- [Migration evidence](references/migration.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Consume the published binary from JDK 21 without the producer build. Repeat on 25. Check both class loading and real invocation.
- Verify a 25-only reference is rejected on the 21 compilation path.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-gradle`, `java-library-api`, `java-testing`, `jvm-diagnostics` only for matching tasks when independently enabled and dependency-valid.

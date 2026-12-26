---
name: java-quality
description: "Use for Java diagnostics and bytecode coverage, Error Prone, SonarLint, JaCoCo and EditorConfig."
---

# Java Quality

Check the Java Quality Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_quality.md + java-quality` pair even with list or stack selection. Apply `java_quality.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Resolve the nearest EditorConfig and formatter, project compiler arguments, annotation processing and selected IDE settings.
2. Capture diagnostic origin, code, location, severity and reproduction. Reconcile CI and editor differences before changing code.
3. Rerun the affected checks and verify source paths, loaded classes and report scope.

## Focused references

- [Compiler, IDE and CI](references/analysis.md)
- [Instrumentation and quality gates](references/coverage.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Reproduce a warning in the imported module. A successful build alone leaves unexecuted IDE inspections unverified.
- Compare class IDs when a tested enhanced entity reports zero coverage.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-testing`, `java-gradle`, `java-ebean` only for matching tasks when independently enabled and dependency-valid.

---
name: java-core
description: "Use for Java types and resource ownership, records, Stream API, nullness and library choice."
---

# Java Core

Check the Java Core Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_core.md + java-core` pair even with list or stack selection. Apply `java_core.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

No required material dependencies.

## Workflow

1. Read module boundaries, build flags, representative callers and supported JVMs. Identify public versus internal types.
2. Choose the smallest representation preserving invariants, ownership, failure modes and interoperability. Check generated members as part of the API.
3. Exercise boundary inputs and downstream compilation. Check resource release on partial construction, short circuit and failure.

## Focused references

- [Records, sealed types and generics](references/records-and-types.md)
- [Stream pipelines](references/streams.md)
- [Nullness, time, numbers and failures](references/contracts.md)
- [Dependency decision order](references/library-selection.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Mutate an input list and one of its elements after construction. Does a record key still work in a map?
- Run a stream terminal operation that can exploit a known size. Ensure an essential write cannot disappear.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-25`, `java-concurrency`, `java-library-api`, `java-data-contracts`, `java-quality`, `code-comment-quality` only for matching tasks when independently enabled and dependency-valid.

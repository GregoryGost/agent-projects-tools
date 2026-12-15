---
name: cpp-20
description: "Use for explicitly selected C++20 targets, concepts, ranges, span, coroutines, concurrency, modules and compatibility with C++17 consumers."
---

# C++20

Use the project's declared C++20 contract for the selected targets. Keep the general ownership, ABI, engineering and diagnostic workflow in `cpp-core`.

## Required Dependencies

- `cpp-core`
- `.agents/rules/cpp_core.md`
- `.agents/rules/cpp_20.md`

The mutual `cpp-20` and `cpp_20.md` dependency is intentional. Check `AGENTS.md`, `AGENT_PROJECT.md` and `.agents/rules/material_dependencies.md` before use. Both pairs must be independently active. The C++20 Profile must specify `C++20`, `cpp_20.md + cpp-20` and the applicable targets even with exact list or stack activation. Report missing or conflicting activation evidence before using this profile. Selection alone authorizes no changes to the base profile or other targets.

## Workflow

1. Identify the requested behavior and authorized changes. For each affected source and interface, map the declared minimum to the actual compiler, flags, library, ABI, CI job and consuming translation units. Resolve discrepancies before depending on a feature.
2. Trace the relevant code through callers, template instantiations and error paths. Determine whether the feature is private, public or visible across a binary boundary. Compare a proposed change with the smallest solution that preserves the supported modes.
3. Load only the references needed below. Check feature levels, ownership, scheduling or overload changes that can falsify the proposed solution. Preserve C++17 contracts and avoid unrelated modernization.
4. Use the existing approved validation commands for changed targets and affected consumers. Report configuration, evidence, observable failure or residual uncertainty and the smallest correction. Identify skipped or unavailable checks.

## References

| Question | Read |
| --- | --- |
| Which features can this configuration use? | [Feature detection](references/feature-detection.md) |
| What changes across standards, API and ABI boundaries? | [Compatibility and migration](references/compatibility-and-migration.md) |
| Which overloads accept the type? | [Concepts and constraints](references/concepts-and-constraints.md) |
| What is evaluated lazily and which iterators survive? | [Ranges and views](references/ranges-and-views.md) |
| Who owns the storage and how many elements are valid? | [Span and lifetimes](references/span-and-lifetimes.md) |
| Who can resume or destroy a suspended frame? | [Coroutines](references/coroutines.md) |
| How does a worker stop and release state? | [Concurrency and cancellation](references/concurrency-and-cancellation.md) |
| What establishes visibility and progress? | [Atomics and synchronization](references/atomics-and-synchronization.md) |
| What must be constant and what can run at runtime? | [Compile-time programming](references/compile-time-programming.md) |
| Do ordering and equality meet the consumer's requirements? | [Comparisons and ordering](references/comparisons-and-ordering.md) |
| What does the selected library guarantee? | [Standard library](references/standard-library.md) |
| Which declarations can importers use? | [Modules](references/modules.md) |
| What costs are observable? | [Performance](references/performance.md) |
| How should a review challenge the result? | [Review checklist](references/review-checklist.md) |
| Which specification or implementation applies? | [Official sources](references/official-sources.md) |

## Optional coordination

Use independently enabled and validated `cpp-cmake` for CMake requirements and module scanning, `cpp-testing` for test execution and fixtures, `cpp-style` for formatting and Qt materials for QObject lifetimes and event loops. No build system, framework, scheduler or additional dependency is implied.

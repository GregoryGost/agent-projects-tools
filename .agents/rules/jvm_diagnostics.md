# JVM Diagnostics rules

Select through `jvm_diagnostics.md` in Active Rules, `jvm-diagnostics` in Active Stack Profiles or the enabled profile with the exact pair. Check the JVM Diagnostics Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `jvm_diagnostics.md + jvm-diagnostics` pair even with list or stack selection.

## Required skills

- `jvm-diagnostics`

## Engineering constraints

- Establish the exact process, permissions and impact before attaching or collecting diagnostics. Treat recordings and dumps as sensitive.
- Distinguish heap, native buffers, stacks, code cache and container limits. Attribute regressions using comparable workloads.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

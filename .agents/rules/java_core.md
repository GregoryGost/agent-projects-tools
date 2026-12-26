# Java Core rules

Select through `java_core.md` in Active Rules, `java-core` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Core Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_core.md + java-core` pair even with list or stack selection.

## Required skills

- `java-core`

## Engineering constraints

- Preserve the minimum supported Java release across handwritten code, generated code and dependencies. Treat preview features as a separate explicit decision.
- Preserve observable order, equality, null and exception contracts. Name the owner of every open resource and mutable value crossing an API boundary.
- Use existing project conventions and approved dependencies first. Record a demonstrated gap, cost and approval before adding a library.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

# Java Resilience rules

Select through `java_resilience.md` in Active Rules, `java-resilience` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Resilience Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_resilience.md + java-resilience` pair even with list or stack selection.

## Required skills

- `java-resilience`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Budget all attempts, waits and backoff against one end-to-end deadline. Retry only operations proven safe for the actual failure window.
- Keep capacity bound until underlying work releases its resources. Reject or degrade explicitly on overload.
- Choose a resilience mechanism only for a defined failure mode. Keep state scoped to the actual dependency or operation.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

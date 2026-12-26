# Java Concurrency rules

Select through `java_concurrency.md` in Active Rules, `java-concurrency` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Concurrency Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_concurrency.md + java-concurrency` pair even with list or stack selection.

## Required skills

- `java-concurrency`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Bound admitted work and retained memory, including waiters, retries and downstream demand. Define a visible overload outcome.
- Keep blocking waits and caller-runs work off event loops. Specify publication and synchronization for shared state.
- Account for accepted tasks through completion, rejection, cancellation and shutdown. A caller timeout alone cannot release capacity still in use.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

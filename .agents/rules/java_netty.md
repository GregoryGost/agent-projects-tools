# Java Netty rules

Select through `java_netty.md` in Active Rules, `java-netty` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Netty Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_netty.md + java-netty` pair even with list or stack selection.

## Required skills

- `java-netty`
- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Engineering constraints

- Document ownership at every reference-counted handoff. Do not release a transferred reference or retain a borrowed view beyond its lifetime.
- Bound frames, queued writes and offloaded tasks. Keep event loops free for I/O and avoid shared mutable handler state without synchronization.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

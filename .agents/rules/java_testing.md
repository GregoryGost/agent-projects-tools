# Java Testing rules

Select through `java_testing.md` in Active Rules, `java-testing` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_testing.md + java-testing` pair even with list or stack selection.

## Required skills

- `java-testing`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Confirm actual test discovery and execution. Keep mocks, seeds, clock, ports and external state isolated.
- Start containers or attach agents only within project permissions. Close resources and preserve diagnostics for failures without leaking data.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

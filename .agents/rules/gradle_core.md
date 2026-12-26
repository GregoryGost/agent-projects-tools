# Gradle Core rules

Select through `gradle_core.md` in Active Rules, `gradle-core` in Active Stack Profiles or the enabled profile with the exact pair. Check the Gradle Core Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `gradle_core.md + gradle-core` pair even with list or stack selection.

## Required skills

- `gradle-core`

## Engineering constraints

- Use the approved Wrapper and compatible daemon JVM. Check plugins and included builds before any upgrade. Configuration can execute code and fetch artifacts.
- Distinguish declared aliases, selected versions, locks and trusted bytes. Preserve verification, scoped repositories and credential handling.
- Resolve conflicting version authorities explicitly. Verify each affected graph with the actual configuration and published metadata where applicable.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

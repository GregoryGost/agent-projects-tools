# Java Gradle rules

Select through `java_gradle.md` in Active Rules, `java-gradle` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Gradle Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_gradle.md + java-gradle` pair even with list or stack selection.

## Required skills

- `java-gradle`
- `java-core`
- `.agents/rules/java_core.md`
- `gradle-core`
- `.agents/rules/gradle_core.md`

## Engineering constraints

- Pin compiler and runtime expectations independently from the Gradle daemon. Check outgoing JVM attributes and actual artifacts.
- Declare processors explicitly and isolate them from the runtime unless required there. Preserve task dependencies between generation, compilation, enhancement, tests and packaging.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

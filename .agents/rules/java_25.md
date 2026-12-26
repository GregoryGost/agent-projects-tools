# Java 25 rules

Select through `java_25.md` in Active Rules, `java-25` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java 25 Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_25.md + java-25` pair even with list or stack selection.

## Required skills

- `java-25`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Distinguish running the build on JDK 25 from publishing Java 25 bytecode or using new APIs. Preserve the declared Java 21 floor where required.
- Do not leak newer types into a 21 API or enable preview implicitly. Match preview compiler, test and runtime to the feature release.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

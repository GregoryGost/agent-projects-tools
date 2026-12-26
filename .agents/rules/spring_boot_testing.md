# Spring Boot Testing rules

Select through `spring_boot_testing.md` in Active Rules, `spring-boot-testing` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Boot Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_boot_testing.md + spring-boot-testing` pair even with list or stack selection.

## Required skills

- `spring-boot-testing`
- `spring-boot`
- `.agents/rules/spring_boot.md`
- `java-testing`
- `.agents/rules/java_testing.md`

## Engineering constraints

- Choose a test context that includes the behavior being asserted. Keep actual filters, transaction boundaries and selected database visible.
- Align dependency lifetime with context reuse. A test rollback cannot undo a separate server transaction.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

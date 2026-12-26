# Spring Boot rules

Select through `spring_boot.md` in Active Rules, `spring-boot` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Boot Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_boot.md + spring-boot` pair even with list or stack selection.

## Required skills

- `spring-boot`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Use the exact Boot dependency set and supported toolchain. Verify modular starters, imports and test modules for the selected 4.1 patch.
- Preserve override semantics and explicit user beans. Verify effective properties without exposing secrets.
- Identify which executor is actually used. Bound admission and ensure the service remains alive for its required lifecycle.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

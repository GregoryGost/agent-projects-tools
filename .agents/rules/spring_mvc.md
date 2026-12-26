# Spring MVC rules

Select through `spring_mvc.md` in Active Rules, `spring-mvc` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring MVC Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_mvc.md + spring-mvc` pair even with list or stack selection.

## Required skills

- `spring-mvc`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Preserve the servlet filter, dispatcher and security contract on normal, async and error paths.
- Bind only writable request fields. Bound uploads before parsing and clean up partial transfers.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

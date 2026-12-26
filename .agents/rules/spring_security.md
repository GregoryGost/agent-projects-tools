# Spring Security rules

Select through `spring_security.md` in Active Rules, `spring-security` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Security Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_security.md + spring-security` pair even with list or stack selection.

## Required skills

- `spring-security`
- `spring-framework`
- `.agents/rules/spring_framework.md`

## Engineering constraints

- Prove chain coverage and authorization for each exposed route, method, dispatcher and management port. Deny unspecified access according to policy.
- Validate credential provenance and token claims. Enforce ownership and tenant isolation even for authenticated callers.
- Do not disable CSRF based solely on a stateless label. Verify browser credential behavior and CORS separately.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

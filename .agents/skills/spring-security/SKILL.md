---
name: spring-security
description: "Use for Spring Security 7 authorization and filter chains, servlet, reactive and method security."
---

# Spring Security

Check the Spring Security Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_security.md + spring-security` pair even with list or stack selection. Apply `spring_security.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Inventory public, authenticated and privileged endpoints. Trace the first matching chain and the first matching authorization rule.
2. Review authentication, session, token validation, method interception and context propagation at actual execution boundaries.
3. Test anonymous, invalid, expired, wrong-audience, wrong-tenant, insufficient-role and allowed callers using the real chain.

## Focused references

- [Chain coverage](references/chains.md)
- [Token and method boundaries](references/identity.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Add a fixture path outside the primary matcher and verify the intended fallback protection.
- Attempt an authorized route with another tenant's object ID and repeat via asynchronous invocation.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-security`, `spring-mvc`, `spring-webflux`, `spring-boot-testing` only for matching tasks when independently enabled and dependency-valid.

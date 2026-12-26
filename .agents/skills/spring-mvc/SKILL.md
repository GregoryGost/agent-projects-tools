---
name: spring-mvc
description: "Use for Spring MVC servlet request handling, validation, versioning and asynchronous dispatch."
---

# Spring MVC

Check the Spring MVC Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_mvc.md + spring-mvc` pair even with list or stack selection. Apply `spring_mvc.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `spring-framework`
- `.agents/rules/spring_framework.md`

## Workflow

1. Trace proxy rewriting, filter chain, handler mapping, content negotiation, conversion and validation.
2. Map failures to the approved status, headers and body. Check committed responses and asynchronous completion.
3. Use MockMvc for dispatch behavior and a real container for connector limits, multipart and disconnect handling.

## Focused references

- [Mapping and validation](references/binding.md)
- [Dispatch and streaming](references/servlet.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Exercise an unknown version, invalid nested field and unsupported content type. Confirm the intended handler and response.
- Drop an async connection and verify work, buffers and temporary files are released.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-security`, `java-rest-openapi`, `java-concurrency`, `spring-boot-testing` only for matching tasks when independently enabled and dependency-valid.

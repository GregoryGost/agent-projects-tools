---
name: java-rest-openapi
description: "Use for REST contracts and OpenAPI 3 for Java, springdoc, Swagger UI and compatibility."
---

# Java REST and OpenAPI

Check the Java REST and OpenAPI Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_rest_openapi.md + java-rest-openapi` pair even with list or stack selection. Apply `java_rest_openapi.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Identify clients and the released baseline. Trace routing, representation, authentication and failure mapping.
2. Compare request acceptance and response guarantees in the correct direction. Check generated clients and external documentation separately.
3. Validate a serialized example, an invalid request and the published OpenAPI document against the actual handler.

## Focused references

- [HTTP and REST semantics](references/http.md)
- [Dialect, springdoc and consumers](references/specification.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Remove a response field or add an enum value in a fixture and check old clients.
- Retry an ambiguous write with the same idempotency key and a changed body. Verify conflict handling.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-mvc`, `spring-webflux`, `spring-security`, `java-data-contracts` only for matching tasks when independently enabled and dependency-valid.

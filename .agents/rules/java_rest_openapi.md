# Java REST and OpenAPI rules

Select through `java_rest_openapi.md` in Active Rules, `java-rest-openapi` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java REST and OpenAPI Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_rest_openapi.md + java-rest-openapi` pair even with list or stack selection.

## Required skills

- `java-rest-openapi`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Preserve the deployed request and response contract including headers, errors, pagination and idempotency. Choose one authoritative contract.
- Validate the emitted specification against the declared dialect and real responses. Restrict documentation and interactive endpoints according to the same access policy as their data.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

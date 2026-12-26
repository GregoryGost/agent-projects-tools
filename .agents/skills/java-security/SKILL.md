---
name: java-security
description: "Use for Java application security and trust boundaries, parsing, egress and secret handling."
---

# Java Security

Check the Java Security Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_security.md + java-security` pair even with list or stack selection. Apply `java_security.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Identify protected effects and the authoritative subject, object, operation and tenant. Match the project's security requirements to applicable ASVS and OWASP API risks.
2. Trace parsing, canonicalization, authorization, remote access, persistence and telemetry. Define a safe failure at each boundary.
3. Use permitted negative fixtures and verify absence of side effects, leaked data and uncontrolled outbound access.

## Focused references

- [Deserialization, expressions and files](references/input.md)
- [Egress, credentials and authorization](references/boundaries.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Try the same object ID under a different test tenant. Verify the decision covers cache hits and background execution.
- Supply a disallowed redirect or external XML reference to an isolated stub and verify no unapproved fetch occurs.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `spring-security`, `java-data-contracts`, `java-http-client`, `java-observability` only for matching tasks when independently enabled and dependency-valid.

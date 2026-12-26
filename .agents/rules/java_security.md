# Java Security rules

Select through `java_security.md` in Active Rules, `java-security` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Security Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_security.md + java-security` pair even with list or stack selection.

## Required skills

- `java-security`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Enforce object and tenant authorization at the effect boundary. Treat configuration, headers, messages and persisted values according to provenance.
- Keep secrets and untrusted executable content out of evaluation, diagnostics and error responses. Restrict resource use before materializing input.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

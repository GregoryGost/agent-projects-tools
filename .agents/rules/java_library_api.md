# Java Library API rules

Select through `java_library_api.md` in Active Rules, `java-library-api` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Library API Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_library_api.md + java-library-api` pair even with list or stack selection.

## Required skills

- `java-library-api`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Preserve the declared source, binary, behavior and wire contracts separately. Compare against the released artifact.
- Keep exported dependency types, service metadata and reflective access available in the final consumed form.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

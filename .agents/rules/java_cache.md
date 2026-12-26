# Java Cache rules

Select through `java_cache.md` in Active Rules, `java-cache` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Cache Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_cache.md + java-cache` pair even with list or stack selection.

## Required skills

- `java-cache`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Keep the authoritative store and staleness budget explicit. Include tenant, authorization and representation dimensions in cache identity where relevant.
- Bound local retention and remote key lifetime. Verify invalidation, stampede controls and failure policy across every writer.
- Verify the actual provider, serializer and proxy boundary. Distinguish method return, transaction commit and cache write completion before promising read-after-write consistency.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

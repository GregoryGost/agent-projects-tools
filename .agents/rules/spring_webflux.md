# Spring WebFlux rules

Select through `spring_webflux.md` in Active Rules, `spring-webflux` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring WebFlux Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_webflux.md + spring-webflux` pair even with list or stack selection.

## Required skills

- `spring-webflux`
- `spring-framework`
- `.agents/rules/spring_framework.md`
- `java-concurrency`
- `.agents/rules/java_concurrency.md`

## Engineering constraints

- Keep event loops nonblocking. Bound concurrency, buffering, queued work and total bytes, including blocking bridges.
- Propagate cancellation and context through one owned chain. Release owned pooled buffers exactly once on every exit.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

# Spring Framework rules

Select through `spring_framework.md` in Active Rules, `spring-framework` in Active Stack Profiles or the enabled profile with the exact pair. Check the Spring Framework Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `spring_framework.md + spring-framework` pair even with list or stack selection.

## Required skills

- `spring-framework`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Identify the real interceptor boundary and transaction manager. Do not promise advice on a call that bypasses the proxy.
- Do not assume thread-bound transactions, credentials or diagnostic context propagate into asynchronous or reactive work.
- Choose event delivery based on required durability and the commit boundary.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

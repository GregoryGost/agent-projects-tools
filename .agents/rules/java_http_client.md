# Java HTTP Client rules

Select through `java_http_client.md` in Active Rules, `java-http-client` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java HTTP Client Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_http_client.md + java-http-client` pair even with list or stack selection.

## Required skills

- `java-http-client`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Identify the actual transport and customizers. Do not add a reactive server just to use WebClient.
- Bound acquisition and operation time, response bytes and concurrency. Consume or close every owned body including errors.
- Retry only within a single budget and with an operation and body safe for replay. Preserve transport security and credential scope.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

# Java Service E2E Testing rules

Select through `java_service_e2e_testing.md` in Active Rules, `java-service-e2e-testing` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Service E2E Testing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_service_e2e_testing.md + java-service-e2e-testing` pair even with list or stack selection.

## Required skills

- `java-service-e2e-testing`
- `java-testing`
- `.agents/rules/java_testing.md`

## Engineering constraints

- Use uniquely owned fixtures, endpoints and credentials. Bound waits and clean up only resources created for the run.
- Drive a real external boundary and observe durable effects independently. Report all substituted dependencies and untested failure windows.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

# Java Data Contracts rules

Select through `java_data_contracts.md` in Active Rules, `java-data-contracts` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Data Contracts Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_data_contracts.md + java-data-contracts` pair even with list or stack selection.

## Required skills

- `java-data-contracts`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Identify the mapper actually used by each endpoint, broker, store and configuration source. Preserve existing wire identities and defaults.
- Validate structure and resource limits before expensive conversion. Never enable arbitrary polymorphic or executable input types.
- Separate nullness analysis, runtime validation and persistence constraints. Check construction paths that bypass normal validation.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

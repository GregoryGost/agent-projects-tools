# Java Configuration rules

Select through `java_config.md` in Active Rules, `java-config` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Configuration Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_config.md + java-config` pair even with list or stack selection.

## Required skills

- `java-config`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Determine the configuration engine and winning source per key. Do not apply Spring precedence to MicroProfile or assume vendor extensions are portable.
- Keep secret values out of logs, errors and test snapshots. Validate the complete effective configuration before activating dependent resources.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

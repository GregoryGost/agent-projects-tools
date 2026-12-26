# Java Quality rules

Select through `java_quality.md` in Active Rules, `java-quality` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java Quality Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_quality.md + java-quality` pair even with list or stack selection.

## Required skills

- `java-quality`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Match the actual module, source set, toolchain and generated sources before interpreting diagnostics. Do not suppress a gate to claim a pass.
- Keep IDE findings separate from command-line or CI results. Match coverage data to the exact class definitions seen by the agent.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

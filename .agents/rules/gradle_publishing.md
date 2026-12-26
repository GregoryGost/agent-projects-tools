# Gradle Publishing rules

Select through `gradle_publishing.md` in Active Rules, `gradle-publishing` in Active Stack Profiles or the enabled profile with the exact pair. Check the Gradle Publishing Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `gradle_publishing.md + gradle-publishing` pair even with list or stack selection.

## Required skills

- `gradle-publishing`
- `gradle-core`
- `.agents/rules/gradle_core.md`

## Engineering constraints

- Distinguish a consumable library, a constraints platform and an executable archive. Publish only the intended component.
- Validate generated POM, Gradle Module Metadata and actual artifacts in an isolated repository. Remote publishing, signing and shared local repository writes require authorization.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

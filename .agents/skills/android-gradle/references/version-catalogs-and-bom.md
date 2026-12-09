# Version catalogs and BOMs

- Catalog aliases centralize declared coordinates/versions and plugin aliases; they do not enforce the resolved dependency graph. Trace constraints, platform/BOM and conflict resolution with actual configurations.

- Use existing aliases and consistent grouping; do not duplicate version authority. Prefer regular platform where appropriate; enforcedPlatform exports forceful constraints and must be intentional.

- Versionless dependencies under a BOM still require a matching platform on the consuming configuration. No accidental version changes by alias rename or bundle expansion.

- Inspect dependencies/dependencyInsight per relevant variant, including test, processor and runtime graphs; compare lock and verification policy independently.

## Primary sources

- https://docs.gradle.org/current/userguide/version_catalogs.html
- https://docs.gradle.org/current/userguide/platforms.html
- https://developer.android.com/build/dependencies

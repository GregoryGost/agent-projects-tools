# Convention plugins and build logic

- Use existing build-logic/included build or buildSrc conventions when shared settings justify them. Distinguish plugin classpath, pluginManagement and project dependency catalogs; included builds have independent settings and may need explicit catalog import.

- Prefer typed plugin APIs and lazy inputs, centralize only common policy; preserve per-module overrides and variant configuration. Do not introduce global mutation of allprojects/subprojects or hidden dependency injection.

- Treat build logic as executable code with permissions, dependencies and independent test/version needs. No auto-downloads or unapproved structural migration.

- Validate plugin compilation/application and representative modules, including configuration cache where selected.

## Primary sources

- https://docs.gradle.org/current/userguide/implementing_gradle_plugins_convention.html
- https://docs.gradle.org/current/userguide/composite_builds.html

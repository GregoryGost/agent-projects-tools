# Gradle Kotlin DSL

- Read settings.gradle.kts, project/module scripts, plugin management, dependency resolution management, included builds and convention plugins. Distinguish settings/plugin/project scopes and generated accessors.

- Prefer typed public extensions and lazy Provider/Property/task registration; avoid eager get/configuration-time I/O and afterEvaluate ordering hacks. Declare task inputs/outputs and dependencies through providers, not path guessing.

- Use project conventions; don't convert Groovy or rewrite build logic just because Kotlin DSL is available. Verify selected Gradle/AGP API and compilation context.

- Validate affected configuration and task graph plus actual tasks; help or dry-run can execute configuration code and are not read-only.

## Primary sources

- https://docs.gradle.org/current/userguide/kotlin_dsl.html
- https://docs.gradle.org/current/userguide/lazy_configuration.html
- https://developer.android.com/build

# Gradle 9, Wrapper and Groovy DSL

Check scripts, Wrapper JAR and `distributionSha256Sum` against trusted provenance before executing. Gradle 9 needs Java 17+ to run. Java 25 support for running Gradle and toolchains starts at 9.1.0. Select a release also supported by the actual plugins, especially AGP. Keep compatible earlier builds on their own matrix.

Read `settings.gradle`, `build.gradle`, conventions and plugin management in evaluation order. In Groovy DSL use explicit property assignment such as `description = 'API'`. Distinguish deprecated generated space assignment from real method calls such as `implementation(platform(...))`. Preserve lazy `Provider` wiring and use task registration and configuration avoidance.

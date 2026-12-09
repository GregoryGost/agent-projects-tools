# AGP and Gradle compatibility

- Inventory wrapper distribution, AGP plugin version, actual Gradle daemon JDK, module plugins, Kotlin mode and SDK/NDK versions from effective build and CI; distinguish IDE JDK from CLI/daemon JDK. Read release notes and compatibility matrix for the selected AGP and Gradle.

- Do not infer compatibility from latest docs, a locally installed SDK or successful IDE sync. Check maximum supported compileSdk, minimum Gradle/JDK and API behavior; separate build-tool upgrade from targetSdk migration.

- Prefer public supported DSL and API; preserve project minimum and supported build matrix. No automatic SDK download or version bump.

- Evidence: resolved versions, affected configure/build/lint and exact toolchain/variant; distinguish version mismatch from source error.

## Primary sources

- https://developer.android.com/build/releases/gradle-plugin
- https://docs.gradle.org/current/userguide/compatibility.html

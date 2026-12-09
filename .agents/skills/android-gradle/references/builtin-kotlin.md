# AGP built-in Kotlin

- AGP 9.0 enables built-in Kotlin by default. Inspect actual module mode and AGP/KGP release notes; earlier AGP uses external Kotlin Android plugin. Do not apply org.jetbrains.kotlin.android alongside built-in Kotlin. KMP plugin is not replaced; use its documented Android library integration.

- Move old android.kotlinOptions and Kotlin source-set configuration to supported new DSL as required. Existing Kotlin compiler plugins (Compose, serialization) remain separate; check actual resolved KGP, plugin alignment and version constraints instead of assuming catalog value equals effective compiler.

- kotlin-kapt is incompatible with built-in Kotlin; prefer supported KSP migration if authorized, or documented version-matched legacy-kapt for applicable releases. Avoid permanent opt-out/old DSL flags; do not silently migrate or pin to latest. AGP 9.6 changes default/minimum KGP resolution and KSP constraints; consult the selected version.

- Validate generated sources, every affected variant, actual compiler options/bytecode, lint and tests; IDE sync and --dry-run are not compile acceptance.

## Primary sources

- https://developer.android.com/build/migrate-to-built-in-kotlin
- https://developer.android.com/build/releases/gradle-plugin
- https://developer.android.com/build/migrate-to-ksp

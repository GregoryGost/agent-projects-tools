# KSP and compiler plugins

- Determine effective Kotlin compiler/KGP, AGP mode, KSP, kapt, Compose compiler, serialization and processor versions from build resolution; consult each compatible release. KSP versioning differs across generations; avoid formula-based matching.

- Use supported KSP or documented kapt setup only for selected libraries and generated sources; keep processor dependencies on correct configurations. Inspect errors in generated sources and incremental behavior; never edit generated output as a fix.

- For Kotlin 2.x Compose compiler plugin verify its Kotlin version alignment and selected compiler options. Compose BOM aligns libraries, not the compiler plugin. Preserve module plugin mode under AGP built-in Kotlin.

- Validate processors/generated contracts and compile actual main/test variants; no implicit migration or blanket opt-ins.

## Primary sources

- https://developer.android.com/build/migrate-to-ksp
- https://developer.android.com/develop/ui/compose/compiler
- https://developer.android.com/build/migrate-to-built-in-kotlin
- https://kotlinlang.org/docs/ksp-overview.html

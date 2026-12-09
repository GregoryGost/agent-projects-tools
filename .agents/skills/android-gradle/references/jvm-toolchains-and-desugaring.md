# JDK, bytecode and desugaring

- Distinguish Gradle/daemon JDK, Java/Kotlin compilation toolchain, Java source/target/release, Kotlin jvmTarget, Android runtime APIs and desugaring. A build JDK does not determine device API availability.

- Align Java/Kotlin targets per affected compilation and AGP/KGP constraints; configure toolchains explicitly if project uses them. Check supported Java language features and core-library desugaring artifacts versus minSdk.

- Do not introduce unavailable java.* APIs because bytecode compiles; guard Android API and inspect lint. Avoid changing target compatibility just to bypass mismatched target warnings.

- Inspect effective compiler arguments and bytecode if relevant; run target API tests for desugared behavior.

## Primary sources

- https://developer.android.com/build/jdks
- https://developer.android.com/studio/write/java8-support
- https://docs.gradle.org/current/userguide/toolchains.html

# Android Gradle rules

Activate only through exact android_gradle.md Active Rules entry, android-gradle Active Stack Profiles entry, or enabled Android Gradle Profile naming the exact pair. File presence is not activation.

## Required skills

- android-gradle
- `gradle-core`
- `.agents/rules/gradle_core.md`

## Engineering constraints

- Establish Wrapper, actual Gradle/AGP/JDK/KGP, SDK/NDK/CMake, module plugins, repositories and effective variants before proposing changes. Use selected versions and release notes; no implicit upgrade or toolchain installation.
- Respect built-in Kotlin versus external plugin mode, public DSL/Variant API, compiler-plugin compatibility and Java/Kotlin bytecode/toolchain/desugaring distinctions. Do not repair configuration by adding legacy flags or plugins blindly.
- Preserve dependency provenance, locking and verification policies, signing and variant contracts. Never disable verification, blindly accept regenerated trust metadata, add arbitrary repositories or silently change versions/locks.
- Treat Gradle sync/help/configure/tasks, resolution, build, install and tests as potentially executing code, downloading, writing caches or altering devices. Use only authorized project commands and actual selected validation.
- Verify final affected variants, merged manifest, dependencies, lint, artifacts/signatures/ABI and release/minified behavior as applicable; distinguish sync, dry run, compile and installed runtime evidence. Report unavailable required checks as NOT VERIFIED.
- Coordinate with independently active kotlin-core, android-core, android-ndk-jni, cmake-core, android-testing and android-security for their respective boundaries. This skill does not require Kotlin code, any native language, any specific AGP version or a UI framework.
- Use focused android-gradle references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.

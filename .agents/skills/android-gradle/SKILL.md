---
name: android-gradle
description: "Use for Android Gradle Plugin, Gradle Kotlin DSL, built-in Kotlin, variants, dependency locking and verification, native packaging, lint and reproducible CI."
---

# Android Gradle

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_gradle.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- `gradle-core`
- `.agents/rules/gradle_core.md`

Activate both Gradle Core materials independently. Use that package for Wrapper integrity, DSL, repository policy, version selection, locking, verification, shared build logic and caches. Apply the Android constraints below to each affected variant. AGP controls R8 and Android resource shrinking. JVM ProGuard is independent.

## Workflow and engineering defaults

1. Establish Wrapper, actual Gradle/AGP/JDK/KGP, SDK/NDK/CMake, module plugins, repositories and effective variants before proposing changes. Use selected versions and release notes; no implicit upgrade or toolchain installation.
2. Respect built-in Kotlin versus external plugin mode, public DSL/Variant API, compiler-plugin compatibility and Java/Kotlin bytecode/toolchain/desugaring distinctions. Do not repair configuration by adding legacy flags or plugins blindly.
3. Preserve dependency provenance, locking and verification policies, signing and variant contracts. Never disable verification, blindly accept regenerated trust metadata, add arbitrary repositories or silently change versions/locks.
4. Treat Gradle sync/help/configure/tasks, resolution, build, install and tests as potentially executing code, downloading, writing caches or altering devices. Use only authorized project commands and actual selected validation.
5. Verify final affected variants, merged manifest, dependencies, lint, artifacts/signatures/ABI and release/minified behavior as applicable; distinguish sync, dry run, compile and installed runtime evidence. Report unavailable required checks as NOT VERIFIED.

Load only relevant references. Establish actual requirements and verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| AGP and Gradle compatibility | references/agp-and-gradle-compatibility.md |
| AGP built-in Kotlin | references/builtin-kotlin.md |
| JDK, bytecode and desugaring | references/jvm-toolchains-and-desugaring.md |
| Variants and source sets | references/build-variants-and-source-sets.md |
| KSP and compiler plugins | references/ksp-and-compiler-plugins.md |
| Manifest and resource merging | references/manifest-and-resource-merging.md |
| Native build integration | references/native-build-integration.md |
| APK, AAB and signing | references/apk-aab-and-signing.md |
| R8 and resource shrinking | references/r8-and-resource-shrinking.md |
| Gradle diagnostics and Android Lint | references/gradle-diagnostics-and-lint.md |
| CI and reproducible builds | references/ci-and-reproducibility.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Coordinate with independently active kotlin-core, android-core, android-ndk-jni, cmake-core, android-testing and android-security for their respective boundaries. This skill does not require Kotlin code, any native language, any specific AGP version or a UI framework.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.

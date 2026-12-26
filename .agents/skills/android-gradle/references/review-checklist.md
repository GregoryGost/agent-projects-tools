# Android Gradle critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Establish Wrapper, actual Gradle/AGP/JDK/KGP, SDK/NDK/CMake, module plugins, repositories and effective variants before proposing changes. Use selected versions and release notes; no implicit upgrade or toolchain installation.
- [ ] Respect built-in Kotlin versus external plugin mode, public DSL/Variant API, compiler-plugin compatibility and Java/Kotlin bytecode/toolchain/desugaring distinctions. Do not repair configuration by adding legacy flags or plugins blindly.
- [ ] Preserve dependency provenance, locking and verification policies, signing and variant contracts. Never disable verification, blindly accept regenerated trust metadata, add arbitrary repositories or silently change versions/locks.
- [ ] Treat Gradle sync/help/configure/tasks, resolution, build, install and tests as potentially executing code, downloading, writing caches or altering devices. Use only authorized project commands and actual selected validation.
- [ ] Verify final affected variants, merged manifest, dependencies, lint, artifacts/signatures/ABI and release/minified behavior as applicable; distinguish sync, dry run, compile and installed runtime evidence. Report unavailable required checks as NOT VERIFIED.

## Task-specific coverage

- [ ] AGP and Gradle compatibility: Evidence: resolved versions, affected configure/build/lint and exact toolchain/variant; distinguish version mismatch from source error. See [reference](agp-and-gradle-compatibility.md).
- [ ] Gradle Kotlin DSL: Validate affected configuration and task graph plus actual tasks; help or dry-run can execute configuration code and are not read-only. See [reference](../../gradle-core/references/gradle-kotlin-dsl.md).
- [ ] AGP built-in Kotlin: Validate generated sources, every affected variant, actual compiler options/bytecode, lint and tests; IDE sync and --dry-run are not compile acceptance. See [reference](builtin-kotlin.md).
- [ ] JDK, bytecode and desugaring: Inspect effective compiler arguments and bytecode if relevant; run target API tests for desugared behavior. See [reference](jvm-toolchains-and-desugaring.md).
- [ ] Version catalogs and BOMs: Inspect dependencies/dependencyInsight per relevant variant, including test, processor and runtime graphs; compare lock and verification policy independently. See [reference](../../gradle-core/references/version-catalogs-and-bom.md).
- [ ] Dependency resolution and repositories: Verify affected runtime/compile/test and processor graphs; note offline cache limitations and do not fetch dependencies without permission. See [reference](../../gradle-core/references/dependency-resolution.md).
- [ ] Dependency locking: Re-run relevant tasks without write/update flags under normal policy; preserve lockfiles with code changes and report uncovered configurations. See [reference](../../gradle-core/references/dependency-locking.md).
- [ ] Dependency verification: Validate strict normal resolution with intended metadata on relevant build/CI tasks; distinguish an offline cache from independent authenticity evidence. See [reference](../../gradle-core/references/dependency-verification.md).
- [ ] Convention plugins and build logic: Validate plugin compilation/application and representative modules, including configuration cache where selected. See [reference](../../gradle-core/references/convention-plugins.md).
- [ ] Variants and source sets: Inspect merged manifests/resources and effective dependencies for every required variant, not just debug; test missing variant matching and release behavior. See [reference](build-variants-and-source-sets.md).
- [ ] KSP and compiler plugins: Validate processors/generated contracts and compile actual main/test variants; no implicit migration or blanket opt-ins. See [reference](ksp-and-compiler-plugins.md).
- [ ] Manifest and resource merging: Use selected manifest merger output and artifact inspection, test relevant runtime behavior and verify exact variant. See [reference](manifest-and-resource-merging.md).
- [ ] Native build integration: Check actual final APKs generated from bundle, load symbols and runtime separately; no tool installation without authorization. See [reference](native-build-integration.md).
- [ ] APK, AAB and signing: Evidence: artifact hashes, apksigner verify, bundletool validation/actual generated splits and authorized install/launch; distribution upload is a separate side effect. See [reference](apk-aab-and-signing.md).
- [ ] R8 and resource shrinking: Test minified release equivalent with actual startup and affected features; debug success is insufficient. See [reference](r8-and-resource-shrinking.md).
- [ ] Build performance and caching: Compare representative warm/cold builds under the same conditions; no performance claim from one run. See [reference](../../gradle-core/references/build-performance-and-caching.md).
- [ ] Gradle diagnostics and Android Lint: Verify relevant lint reports and tasks, including release-specific issues; document command, variant, result and limitations. See [reference](gradle-diagnostics-and-lint.md).
- [ ] CI and reproducible builds: Verify clean isolated CI environment when available; stop owned emulators/log collectors, report blocked checks and don't deploy/publish without authorization. See [reference](ci-and-reproducibility.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.

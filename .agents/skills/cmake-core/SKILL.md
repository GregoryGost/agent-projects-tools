---
name: cmake-core
description: "Use for language-neutral CMake build engineering: language, targets, dependencies, generators, presets, toolchains, diagnostics, CTest, installation, packaging and reproducibility."
---

# CMake Core — version-aware build engineering

## Activation and scope

Read AGENTS.md, CODEX_PROJECT.md and the actual relevant build configuration. This standalone skill has no required material dependencies. Apply cmake_core.md only when independently active. CMake does not imply C, C++, Qt or another language/framework profile. Do not silently activate any material or migrate a project to CMake.

## Workflow

1. Establish the task and permission boundary before invoking tools. Read the affected CMakeLists.txt, included modules, parent/subproject boundaries, presets, toolchain, dependency manifests, cache (if present), targets, consumers and CI. Determine minimum supported CMake/policies, installed version, generator, enabled languages, compiler/SDK/architecture and configuration.
2. Trace the effective target graph, compile/link usage requirements, generated inputs, dependency resolution and output/installation contracts. Diagnose configure, generate, build, test and install as distinct stages; do not infer effective flags from one variable.
3. Prefer the smallest target-scoped change that preserves the actual project contract, supported minimum versions, language selection, ABI and dependency policy. Avoid speculative features, build system migration, global flags and template rewrites.
4. Resolve all side effects before using project-declared commands. Configure/generate, dependency discovery, build (including auto-regeneration), tests, install and package may execute project code, write state, fetch dependencies or contact services. No implicit downloads, installs, toolchain/generator switch, deployment or new validation targets.
5. Check affected compile/link and downstream consumers, generated files, tests, installation or package only as required by the task and declared matrix. Use actual effective commands and diagnostic provider. Record exact snapshot, command, CMake version, target, toolchain, configuration and observed results; mandatory unavailable/stale/mismatched checks are NOT VERIFIED.

## Reference routing

| Need | Reference |
| --- | --- |
| Language, quoting, variable/cache scopes, functions and modules | references/language-and-scopes.md |
| Minimum versions, policies, version-sensitive APIs | references/versions-and-policies.md |
| Target graph, usage requirements, target types | references/targets-and-usage-requirements.md |
| Compile/link options, features, definitions, includes | references/compiler-and-linker-settings.md |
| Generator expressions and language/configuration selection | references/generator-expressions.md |
| Single/multi-config generators, presets and commands | references/generators-and-presets.md |
| Toolchains, SDKs, host/target and feature probes | references/toolchains-and-cross-compilation.md |
| find_package, FetchContent, ExternalProject, dependency providers | references/dependency-management.md |
| Custom commands, generated sources and incremental builds | references/custom-commands-and-generated-files.md |
| Compilation database and selected IDE/provider | references/compilation-database.md |
| Configure logs, File API, trace and failure isolation | references/build-diagnostics.md |
| CTest registration, filters, fixtures and actual execution | references/ctest.md |
| Install/export and relocatable consumer packages | references/installation-and-exports.md |
| CPack and packaging boundaries | references/packaging.md |
| PCH, unity, IPO/LTO, cache and parallelism | references/build-performance.md |
| Dependency provenance, reproducibility and CI | references/reproducibility-and-ci.md |
| Evidence-based acceptance and review | references/review-checklist.md |
| Versioned official contracts and supplemental guidance | references/official-sources.md |

Load only relevant references. Coordinate language/ABI concerns with independently active c-core/c-build or cpp-core/cpp-cmake; test design and framework semantics belong to independently active specialized materials. CMake mechanics are owned here, not duplicated in language overlays.

When independently active, android-ndk-jni owns Android NDK/ABI/API/page-size and loader contracts, android-gradle owns AGP externalNativeBuild and APK/AAB packaging. CMake target/toolchain mechanics remain here. Neither Android material is required for general CMake.

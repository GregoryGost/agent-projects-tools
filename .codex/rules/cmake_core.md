# CMake Core rules

Activate only through the exact cmake_core.md Active Rules entry, cmake-core Active Stack Profiles entry, or an enabled CMake Profile naming the exact cmake_core.md + cmake-core pair. CMake file presence, an installed executable or a task mention does not activate materials. Do not impose CMake on projects using other build systems.

## Required skills

- cmake-core

## Engineering constraints

- Inspect the affected project and consumer graph, included modules, minimum/installed CMake, policies, enabled languages, actual generator, presets, toolchain, dependency sources, effective configuration and CI matrix. CMake and language/framework versions are separate; do not silently raise minimums or enable extra languages.
- Prefer target-local build and usage requirements; distinguish PRIVATE/PUBLIC/INTERFACE from target visibility and source-language semantics. Preserve existing valid builds, ABI, exported package contracts and the smallest authorized scope.
- Keep configure/generate/build/test/install/package stages distinct. Verify actual supported command/preset, source and binary directories, environment, configuration and side effects before execution. Build may reconfigure; CMake scripts, package config files, custom targets, tests and packaging may execute code. Do not silently fetch/install dependencies, change toolchains/generators, clean shared artifacts, deploy or publish.
- Verify actual compile/link context, generated inputs, affected consumers and requested validation matrix. Compilation database export is generator-dependent; do not fabricate one or equate IDE, compile, link, test and runtime evidence.
- Preserve host/target separation, package provenance, relocatable exports where applicable, incremental correctness and configuration-specific outputs. Never claim one build covers another platform/configuration, or a zero-test invocation proves expected tests passed.
- Use project-declared workflows and version-specific official documentation. Record exact checks and mark required missing/stale/mismatched checks NOT VERIFIED. Release only exclusively owned temporary resources and verify cleanup according to AGENTS.md.
- Use language/framework/testing overlays only when independently active and dependency-valid. See cmake-core/references for focused guidance.

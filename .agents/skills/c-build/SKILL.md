---
name: c-build
description: "Use for C-specific compilation, linking, ABI, Make/Meson, cross compilation and diagnostic build context; coordinate CMake mechanics with cmake-core."
---

# C Build — version-aware C engineering

## Activation

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/config. Use c_build.md only when independently active. File presence or mentioning C is not activation; this skill does not activate rules or other overlays. Respect request routing and declared dependency validation.

## Required Dependencies

- c-core
- .agents/rules/c_core.md

## Workflow

1. Identify existing build system, version, target graph, per-TU flags, compiler/SDK/libc, linker and actual configured variants. Distinguish host/target and C/C++.
2. Preserve target-local compilation/link requirements, ABI, public usage requirements, dependency selection and reproducibility; no mandatory build system or compiler switch.
3. Use actual supported diagnostic database/provider; verify configure/build side effects and authorization before executing. No automatic installs, downloads, generator change or global flag churn.
4. Validate scoped compile/link and actual supported matrix, report exact configuration and gaps. Coordinate with c-testing/c-style or C++ overlays only when independently active.

## Build-system coordination

For CMake-specific work use independently active cmake-core and cmake_core.md; if either is missing/inactive, report the missing selection before CMake-specific engineering; do not apply inactive materials or mutate the profile implicitly. This skill owns C-specific compiler/linker, ABI and language requirements, not CMake mechanics. Make/Meson and other builds do not need CMake materials. Coordinate C++ only when independently active.

## Reference routing

- references/compiler-and-linker.md — compiler and linker.
- references/cmake.md — C-specific requirements for CMake targets.
- references/make-and-meson.md — make and meson.
- references/cross-compilation.md — cross compilation.
- references/compilation-database.md — compilation database.
- references/optimization-and-hardening.md — optimization and hardening.
- references/official-sources.md — official sources.

Load only relevant references; use official-sources.md for version-sensitive or disputed contracts.

When independently active, android-ndk-jni owns Android NDK public API/ABI/ELF, JNI and page-size runtime constraints; android-gradle owns AGP integration and packaging. C-specific compilation/link and cross-build evidence remain here. Android is not a hard dependency.

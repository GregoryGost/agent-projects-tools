---
name: cpp-cmake
description: "Use for C++-specific CMake engineering: language standards, toolchain/ABI, mixed C/C++, C++ modules, library interfaces, diagnostics and Qt target integration."
---

# C++ CMake — specialization of CMake Core

## Required Dependencies

- cmake-core
- cpp-core
- .agents/rules/cmake_core.md
- .agents/rules/cpp_core.md

Validate all required materials independently through AGENTS.md and material_dependencies.md before applying this skill. Apply cpp_cmake.md only when independently active. General CMake mechanics, command authorization and validation belong to cmake-core. Do not require CMake for non-CMake C++ projects.

## Workflow

1. Apply cmake-core investigation to the actual build graph. Resolve C++ standard/features, compiler and standard library/runtime, ABI, per-TU settings, linker driver, public headers and actual consumers. Treat C and C++ as separate languages.
2. Preserve target-specific C++ requirements and interface contracts: standard/features, extension policy, ABI, exceptions/RTTI, runtime/CRT, visibility, generated headers, mixed-language boundaries. Verify actual version and supported generator/compiler.
3. For modules, header-only/shared/static/plugin targets, inspect compilation/link and consumer constraints rather than imposing new project structure.
4. For existing Qt targets, honor chosen Qt package/SDK/minor, target helpers, autogen and resource/finalization handling. Use framework semantics only with independently active applicable Qt materials.
5. Validate authorized affected configurations and consumers using cmake-core evidence workflow; cpp-core owns language correctness and diagnostic semantics. No unrequested build-system migration, downloads, tool installation, deployment or new test targets.

## Reference routing

- references/cpp-standards-and-features.md — C++ dialect, compile features and public requirements.
- references/cpp-toolchains-and-abi.md — compiler, stdlib/runtime, ABI and linkage.
- references/mixed-c-and-cpp.md — language selection and C/C++ boundaries.
- references/cpp-modules.md — C++20 modules, scanning and support matrix.
- references/cpp-library-targets.md — template/header-only/binary library and plugin consumers.
- references/cpp-diagnostics.md — C++-specific translation-unit/header diagnostics.
- references/qt-cmake-and-review.md — Qt integration (only when applicable Qt materials are independently active).
- references/official-sources.md — version-specific C++/Qt sources.

General references are in cmake-core/references; load task-relevant files there instead of duplicating them here.

For mixed C++17/C++20 builds, check both private compilation and exported requirements in references/cpp-standards-and-features.md. Coordinate C++20 language semantics with `cpp-20` only within its independently active, validated scope.

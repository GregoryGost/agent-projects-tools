# C++ CMake rules

Activate only through the exact cpp_cmake.md Active Rules entry, cpp-cmake Active Stack Profiles entry, or an enabled C++ CMake Profile naming the exact cpp_cmake.md + cpp-cmake pair. CMake is not imposed on non-CMake projects.

## Required skills

- cpp-cmake
- cpp-core
- cmake-core

Required rules (independently active): .agents/rules/cpp_core.md and .agents/rules/cmake_core.md.

## C++-specific constraints

- Apply the independently active cmake-core materials for common build graph, dependency, generator, preset, diagnostic database, side-effect and validation requirements. This rule specializes C++ only.
- Resolve effective per-target CXX_STANDARD, CXX_STANDARD_REQUIRED, CXX_EXTENSIONS or compile features, C++ compiler/toolset, standard library/runtime, exceptions/RTTI, architecture, ABI, visibility, public usage and consumer linkage. Do not silently raise the language standard or CMake minimum.
- Distinguish C and C++ translation units, source-language options and final linker driver. Preserve C ABI and mixed-language linkage; no requirement to enable C or CXX when the project does not use it.
- Use supported module scanning/file sets only when the actual C++ standard, CMake, compiler and generator support them; preserve existing headers/templates and binary consumer compatibility.
- For Qt, follow separately active qt-core / qt-quick-qml and actual Qt SDK/minor. Respect AUTOMOC/AUTOUIC/AUTORCC, generated sources, resource/QML and finalization semantics; no assumed Qt 6.8+ minimum.
- Verify affected C++ compile/link and downstream consumers with actual flags/configuration; cpp-core owns C++ analyzer and correctness semantics. Use cmake-core for general build evidence, authorization and NOT VERIFIED reporting.

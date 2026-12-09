# C-specific requirements for CMake targets

Use for C language requirements only. For common CMake engineering under c-build, select the independently active cmake-core + cmake_core.md pair; do not apply either inactive material. No C++ materials are required by C-only builds.

- Preserve a verified C-only language set and effective C dialect; do not enable CXX or treat C files as C++. Resolve per-TU compiler, libc/SDK, extensions and feature/library support separately.
- For a project explicitly choosing strict C17, example target properties: set_target_properties(my_target PROPERTIES C_STANDARD 17 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF). Verify supported compiler/CMake and effective flags; no mandatory standard upgrade. Public language features must match actual consumers.
- Check C ABI/calling convention, exported symbols, C headers, atomics/thread linkage and compiler/libc feature probes in target context. Mixed C/C++ linkage needs actual correct driver and C ABI; C++-specific guidance only with independently active C++ materials.
- For target graph, presets, dependency acquisition, generator/compilation database and CTest mechanics route to independently active cmake-core. If the CMake pair is absent/inactive, report the missing selection for CMake-specific engineering; do not activate it silently. C-specific compiler/linker review remains available.
Sources: [C_STANDARD](https://cmake.org/cmake/help/latest/prop_tgt/C_STANDARD.html), [C_STANDARD_REQUIRED](https://cmake.org/cmake/help/latest/prop_tgt/C_STANDARD_REQUIRED.html), [C_EXTENSIONS](https://cmake.org/cmake/help/latest/prop_tgt/C_EXTENSIONS.html).

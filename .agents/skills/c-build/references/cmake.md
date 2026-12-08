# CMake for C targets

- Verify minimum/installed CMake, generator, preset/toolchain, configured target graph, C language enabled, actual compiler/flags and CI. CMake configuration may execute code, download packages and write cache; run only when authorized.
- Prefer target-local properties and PRIVATE/PUBLIC/INTERFACE usage requirements. Example for a project that explicitly selects strict C17: set_target_properties(my_target PROPERTIES C_STANDARD 17 C_STANDARD_REQUIRED ON C_EXTENSIONS OFF). Verify supported CMake/compiler; C_STANDARD alone can decay to an older standard.
- C_STANDARD, C_STANDARD_REQUIRED, C_EXTENSIONS and target_compile_features describe related but different requirements; don't assume an effective compiler flag merely from a property. Respect public consumers' language/compile/link requirements.
- For mixed C/C++ isolate language-specific options and preserve target linker language/ABI. Do not require cpp-cmake or cpp-core for C-only targets; coordinate only with independently active C++ profiles.
- Use existing add_test/CTest and configurations if applicable. Compilation DB export is supported for Makefile/Ninja generators (other generators may need a selected provider); verify current target/config and unity-build limitations. No generator switch by default.
- Verify actual compile/link and intended configs. Consult official CMake docs in official-sources.md.

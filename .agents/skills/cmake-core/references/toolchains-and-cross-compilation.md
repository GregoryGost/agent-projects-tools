# Toolchains and cross compilation

- Resolve build host, target platform/architecture, compiler target, linker, ABI, sysroot, SDK, target runtime and host tools separately. Toolchain files are read early, including in try_compile contexts; use paths relative to CMAKE_CURRENT_LIST_DIR when appropriate, not an assumed source root.
- Set compiler/toolchain through the existing initial configuration; changing compiler, generator or sysroot may require a separate authorized build tree. Do not download SDKs or add emulators.
- Inspect CMAKE_SYSTEM_NAME, CMAKE_SYSTEM_PROCESSOR, CMAKE_SYSROOT and CMAKE_FIND_ROOT_PATH_MODE_* as applicable. Target libraries/includes/packages and host executables may need different search modes. Do not assume a host package or successful host probe applies to target.
- Separate try_compile (compile/link or configured static library probe) from try_run (execution). CMAKE_TRY_COMPILE_TARGET_TYPE=STATIC_LIBRARY can avoid a link in suitable toolchains but cannot prove executable link success. Cross-running needs verified emulator/runner or documented supplied results; do not invent probe results.
- In cross builds generated host tools must be runnable on the build host; a target executable is not automatically runnable. Inspect emulator support and command semantics.
- Android NDK, Apple SDKs, MSVC toolsets and other platform toolchains are version-specific; retain selected project config, ABI matrix and deployment boundaries. Record build-only versus run/test evidence separately.
Sources: [toolchains](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html), [try_compile](https://cmake.org/cmake/help/latest/command/try_compile.html), [try_run](https://cmake.org/cmake/help/latest/command/try_run.html).

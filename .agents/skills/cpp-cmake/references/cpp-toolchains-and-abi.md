# C++ compiler, runtime and ABI

- Identify compiler frontend/toolset, selected stdlib (libstdc++, libc++, MSVC STL where applicable), runtime/CRT, target architecture, ABI/version and exceptions/RTTI. Compiler ID alone is insufficient to identify runtime or compatible flags.
- Preserve binary compatibility, allocator ownership across modules, public structure/layout, name mangling, calling convention, exported symbols and runtime loading. C++ source compatibility is not binary compatibility.
- For MSVC-compatible toolchains, inspect MSVC_RUNTIME_LIBRARY and CMP0091 (3.15+, set before first project/enable_language using MSVC ABI) where supported, rather than blindly rewriting global flags. Match runtime choice to prebuilt library contracts.
- Inspect compiler/linker driver, library ordering, visibility, PIC, shared/static variants and deployment constraints. Do not enable/disable exceptions/RTTI, force ABI macros or select a standard library without actual consumer requirements and authorization.
- Validate actual linked consumer and configurations; cpp-core owns language-level ABI and ownership review, cmake-core owns general toolchain/build mechanics.
Sources: [MSVC_RUNTIME_LIBRARY](https://cmake.org/cmake/help/latest/prop_tgt/MSVC_RUNTIME_LIBRARY.html), [CMP0091](https://cmake.org/cmake/help/latest/policy/CMP0091.html), [toolchains](https://cmake.org/cmake/help/latest/manual/cmake-toolchains.7.html).

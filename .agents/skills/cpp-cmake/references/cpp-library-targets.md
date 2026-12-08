# C++ library and plugin consumers

- Determine whether the library is header-only, compiled static/shared, module/plugin or mixed. cmake-core owns target types, usage propagation and exports; here focus on language/ABI consequences.
- Header-only/template consumers compile definitions in their own translation units; expose required language features, definitions and includes through the interface and avoid ODR violations or accidental dependence on private generated headers. Explicit instantiation is a design choice, not a default optimization.
- Compiled libraries must retain exported API/ABI, runtime/CRT, visibility, debug/release compatibility and allocator/exception boundaries. Plugin MODULE and SHARED roles depend on actual host and platform; do not assume a plugin is a normal consumer library.
- Verify imported binary variants, public template/header consumer compilation and final linkage. Export macros/GenerateExportHeader may be appropriate for an existing portable public library; do not introduce a new visibility scheme or install package unless needed.
- When install/export is in scope, use cmake-core consumer workflow and verify real C++ consumers, not only the library build.
Source: [GenerateExportHeader](https://cmake.org/cmake/help/latest/module/GenerateExportHeader.html), [buildsystem](https://cmake.org/cmake/help/latest/manual/cmake-buildsystem.7.html).

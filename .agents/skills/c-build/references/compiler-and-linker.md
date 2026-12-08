# C compiler, linker and target contracts

- Establish actual compiler executable/version, target triple/architecture, C dialect and extensions, sysroot/libc/SDK, include/define order, optimization, debug info and effective per-TU flags. Mixed C/C++ targets use their own language standards and correct compiler driver/link interface.
- Inspect compile versus link failures, symbol declaration/definition/linkage, library order and usage requirements, static/shared selection, exported visibility/calling conventions and actual dependencies. Do not solve unresolved symbols with arbitrary global link flags or duplicate definitions.
- Preserve project public ABI, runtime/CRT, allocator domains and target-specific export policy. Verify platform-specific loader search/RPATH/install names as applicable, without silently changing deploy paths.
- Use scoped build flags and project-approved configs. No mandatory toolchain/build migration, dependency fetch, global warning suppression or standard upgrade. Identify generated/vendored file ownership.
- Check actual target build and relevant consumer link, including debug/release and supported ABI variants when necessary. Build success is not a substitute for diagnostics/tests. See c-core ABI references and official-sources.md.

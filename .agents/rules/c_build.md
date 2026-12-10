# C Build rules

Activate only via exact c_build.md Active Rules entry, c-build Active Stack Profiles entry, or enabled C Build Profile naming the exact rule/skill pair. Merely mentioning C or having tools installed does not activate materials.

## Required skills

- c-build
- c-core

Required rule: .agents/rules/c_core.md (must be independently active).

## Engineering constraints

- Read actual build/CI, effective per-TU language/flags, target graph, compiler/linker/SDK/libc and ABI. Use project-selected CMake/Make/Meson/other workflow, not an assumed default.
- Keep changes target-scoped, preserve usage requirements, public symbols and target/host distinction; verify actual compiler/linker capabilities and language feature/library support separately.
- Configuration and dependency discovery may execute code, write files or fetch packages; obey request routing. No automatic tool installation, standard upgrade, build system migration, generator switch, global flag churn or dependency fetch.
- For CMake-specific engineering, use independently active cmake_core.md and cmake-core for common CMake mechanics. Do not silently activate them or apply a missing/inactive material. C-specific dialect, compiler/linker, ABI and Make/Meson guidance remain here; no unconditional CMake dependency.
- Check actual compile/link configurations, diagnostic database/provider and affected consumer targets. Required missing/mismatched checks NOT VERIFIED; use optional overlays only when independently active.

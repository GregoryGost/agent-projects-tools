# Compilation context and IDE diagnostic fidelity

- Resolve per-TU effective command, working directory, compiler, language, standard, include/define/sysroot, build variant and target. A compilation database from a different target or stale configure is not evidence for the current one.
- CMake CMAKE_EXPORT_COMPILE_COMMANDS works with Makefile/Ninja generators; unity builds can affect it. Meson and other systems use their actual backend/provider. Do not switch generator or install a capture tool by default.
- For clangd use selected compilation database or proven equivalent; verify header command inference, generated includes and cross driver configuration. For cpptools check actual provider/intelliSenseMode and paths; do not claim Problems panel access without real API.
- Read-only inspection first; generating a DB/configuring may execute scripts, write files or fetch dependencies. Use only authorized project workflow; do not alter editor settings just to silence errors.
- Report diagnostic provider, exact scope/config/version, saved snapshot and gaps. Required missing/stale diagnostics NOT VERIFIED. c-core static-analysis-and-diagnostics.md owns diagnostic semantics.

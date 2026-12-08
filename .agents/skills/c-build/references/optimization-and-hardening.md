# Optimization, hardening and evidence

- First preserve language-defined behavior, ABI and functional contracts. Compiler optimization can reveal existing UB; do not use -O0, blanket aliasing/overflow flags or warning suppression as default fixes. Implementation-specific semantics require explicit verified policy.
- Use representative workload and baseline before changing optimization, LTO or PGO. Check actual compiler/linker/runtime support, profiling data compatibility, build variants and reproducibility. No automatic PGO infrastructure or benchmark service.
- Hardening options are platform/version-specific (e.g. stack protection, supported fortified libc interfaces, PIE/RELRO, control-flow protection); verify compatibility and deployment requirements. They are defense in depth, not replacements for bounds/lifetime checks.
- Keep debug/sanitizer/coverage configurations separate from deployment where required. Preserve fast-math/floating-environment contract; do not enable flags changing semantics without authorization.
- Compare measured results and actual target tests; report configuration and gaps. Do not introduce global flags, new platform security policy or dependencies without need.

# Build performance and optimization

- Distinguish build time from runtime performance. Obtain a representative baseline (clean/incremental, same compiler, configuration, resources and dependency state) before changing settings; avoid blanket optimization/hardening flags.
- target_precompile_headers (3.16+) and unity builds can reduce repeated compilation but affect include order, macro isolation, translation-unit boundaries, diagnostics and incremental behavior; test without them when needed. Unity builds can hide missing includes and affect compilation databases.
- CheckIPOSupported and INTERPROCEDURAL_OPTIMIZATION are version/toolchain/configuration-sensitive; verify compile and link support and ABI/consumer constraints. Do not enable IPO/LTO/PGO simply because a tool advertises it.
- Reuse approved compiler launcher/cache only when compatible with the selected generator, toolchain, target and inputs. Never install cache infrastructure, change shared global cache state or ignore invalidation as an optimization.
- Use bounded parallelism and existing generator-specific pools/jobserver policies; consider memory pressure and generated-file dependency correctness. A successful serial build is not proof of a parallel-safe graph.
- Measure and validate the final configuration; preserve semantics, diagnostics and runtime constraints. Report unmeasured performance as unverified, not improvement.
Sources: [target_precompile_headers](https://cmake.org/cmake/help/latest/command/target_precompile_headers.html), [UNITY_BUILD](https://cmake.org/cmake/help/latest/prop_tgt/UNITY_BUILD.html), [CheckIPOSupported](https://cmake.org/cmake/help/latest/module/CheckIPOSupported.html).

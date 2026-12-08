# Sanitizers and dynamic memory diagnostics

| Tool | Purpose and caveat |
| --- | --- |
| ASan | Detects many invalid memory accesses; not all lifetime/bounds failures. |
| UBSan | Detects enabled categories of UB; no exhaustive ISO coverage. |
| TSan | Detects supported data-race patterns; separate concurrent config. |
| LSan | Leak detection on supported platforms, standalone or integrated with ASan where supported. |
| MSan | Uninitialized-value use; needs compatible instrumented dependencies/runtime for useful results. |
| Valgrind Memcheck | Dynamic memory checking on supported platforms, not a replacement for race/UB tools. |

- Select approved compiler/runtime/target versions and dedicated build/test configs. ASan+UBSan is a common supported combination but verify actual compiler; ASan, TSan and MSan cannot simply be combined. Verify LSan availability and runtime options rather than assume.
- Instrument compile and link stages consistently; identify relevant dependency coverage, debug symbols, optimization and runtime interceptors. Do not attach instrumentation to production targets or persist new flags without authorization.
- Check reports, configured recovery/exit behavior, executed paths, symbolization and tool startup failures. A zero exit code may not mean no sanitizer findings; unsupported runtime is BLOCKED/NOT VERIFIED when required. Never add blanket suppressions or ignore reports to make CI green.
- Bound workload, isolate temp resources and clean up processes/artifacts according to project policy. Re-run affected tests on final snapshot; clean results do not prove absence of leaks/UB/races.
- See official-sources.md for compiler/tool documentation and c-core diagnostics.

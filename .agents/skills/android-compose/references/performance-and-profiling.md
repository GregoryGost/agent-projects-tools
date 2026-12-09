# Compose performance and profiling

- Measure user-visible startup/scroll/animation frame timing using release-like/profileable build and representative device, workload and warmup. Debug instrumentation changes behavior. Distinguish jank, CPU, allocations and recomposition evidence.

- Use Layout Inspector, compiler stability reports, tracing/Perfetto and selected benchmarks to localize actual cost. Do not change stability contracts or add caching based only on counters.

- Baseline Profiles and startup profiles are optional measured optimizations; verify generation/install/use for selected build and preserve production paths.

- Record device, build, data, iterations and before/after distributions; avoid claiming improvement from noisy single run.

## Primary sources

- https://developer.android.com/develop/ui/compose/performance
- https://developer.android.com/topic/performance/baselineprofiles/overview
- https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview

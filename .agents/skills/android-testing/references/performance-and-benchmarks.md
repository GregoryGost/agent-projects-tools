# Performance and benchmarks

- Choose Microbenchmark for isolated hot work and Macrobenchmark for app-level startup/rendering scenarios; use supported runner/build configuration and actual release-like/profileable artifact. Debug run timings are not comparable release evidence.

- Fix scenario, device, build, compilation mode, dataset, warmup, iterations and thermal/network conditions. Use frame/startup distributions and traces rather than a single mean; avoid fabricated thresholds.

- Use Perfetto and appropriate profiling to localize CPU, I/O, allocation, jank or blocking; external trace collection is authorized and sanitized.

- Compare before/after under controlled conditions; report noise, sample size, limitations and stop owned collectors.

## Primary sources

- https://developer.android.com/topic/performance/benchmarking/benchmarking-overview
- https://developer.android.com/topic/performance/benchmarking/macrobenchmark-overview
- https://perfetto.dev/docs/

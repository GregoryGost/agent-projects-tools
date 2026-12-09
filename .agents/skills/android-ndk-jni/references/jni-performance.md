# JNI performance engineering

- Measure end-to-end representative boundary traffic, transitions, marshalling copies, allocation, thread attachment, callback frequency and CPU/latency. JNI overhead varies by runtime and call type; do not infer bottleneck from language boundary alone.

- Prefer coarse calls/batching and explicit bounded buffers when compatible with latency and cancellation. Avoid unnecessary thread hops or global refs; don't replace safe copies with unsound zero-copy.

- FastNative/CriticalNative and related registration/API restrictions are version-sensitive and impose constraints; never use for unbounded/blocking or inappropriate calls. Use only after verified documented compatibility and measurement.

- Compare before/after release-like runtime measurements, correctness, memory/FD/GC costs and tail latency; report conditions and unsupported targets.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/topic/performance/benchmarking/benchmarking-overview

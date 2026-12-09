# Native concurrency and shutdown

- Identify actual thread/Job ownership, callback admission, locks, atomics and native blocking calls. JNI transitions are not synchronization for arbitrary shared memory. Use appropriate active language concurrency materials.

- Implement ordered shutdown: prevent new work, request cancellation/wake blocking I/O, drain/join owned in-flight work, release refs/FD/buffers once safe, publish stopped only when proven. Do not join the current callback thread or hold a lock needed by drain.

- Distinguish timeout/cancel request from confirmed termination; failed drain leaves resources in controlled state and must not free live memory. Avoid native calls blocking Android main thread; callback into UI through its owner.

- Test concurrent start/stop, stop from callback, stale callbacks, cancellation and repeated restarts; measure actual thread/FD state.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://docs.oracle.com/en/java/javase/25/docs/specs/jni/invocation.html

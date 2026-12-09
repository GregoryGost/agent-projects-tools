# Memory, responsiveness and resource leaks

- Enumerate owners of listeners, receiver registrations, cursors, streams, jobs, bitmaps, services and native resources. Pair acquire/release across failure, cancellation and repeated component recreation; distinguish owned from borrowed references.

- Main thread must not block on disk, network, locks or JNI calls with unbounded latency. Profile actual ANR/jank traces; coroutine or background names alone do not prove a call is nonblocking.

- Use selected Android Studio profiler, heap dumps, StrictMode and Perfetto in authorized isolated scenarios; report Java heap/native memory/FD/threads separately. Avoid leak-tool dependencies unless selected.

- Repeat start/stop/recreation and compare retained objects and resource counts after quiescence. Don't infer leak-free from a single heap sample.

## Primary sources

- https://developer.android.com/topic/performance/memory
- https://developer.android.com/topic/performance/vitals/anr
- https://developer.android.com/reference/android/os/StrictMode

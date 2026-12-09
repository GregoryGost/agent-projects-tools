# Native diagnostics and sanitizers

- Choose CheckJNI for JNI contract errors, LLDB/ndk-stack and matching symbol files for native faults, and supported HWASan/ASan/GWP-ASan or other selected tools by NDK/device/ABI. Instrumentation has constraints and overhead; verify actual enablement.

- Capture exact app artifact/build ID, ABI/device/page size, process/thread and stack/tombstone when authorized. Distinguish Java exception, JNI abort, native signal, allocator issue and OS kill; don't infer root cause from a single frame.

- Run representative boundary and repeat lifecycle scenarios with tool-compatible build; native sanitizers do not prove Go/JVM safety or absence of all races. Do not apply unsupported sanitizer combination or mutate production environment.

- Preserve sanitized diagnostics and stop owned processes; report unavailable tools/runtime as NOT VERIFIED.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/ndk/guides/memory-debug
- https://developer.android.com/ndk/guides/hwasan
- https://developer.android.com/ndk/guides/gwp-asan
- https://developer.android.com/ndk/guides/ndk-stack

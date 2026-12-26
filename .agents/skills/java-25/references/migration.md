# Migration evidence

Run approved `jdeps --jdk-internals` and `jdeprscan` checks against the relevant artifact and classpath. Include runtime-only paths, reflection, instrumentation and JNI/FFM in smoke tests. Static scans miss dynamic lookups.

For restricted native access warnings identify the calling module and native library. Check vendor support, loading path and approved narrow launch options. Verify container, test and service launchers separately. Record the original launch command without secrets and the rollback JVM.

# Test isolation and cleanup

- List ownership of AVDs, device installs, app/test data, mock servers, ports, instrumentation, logs, threads/FDs and test accounts. Use unique isolated paths/IDs and setup/teardown on failures, not only success.

- Do not kill shared adb/Gradle/emulator processes or delete unrelated caches/files. Force-stop/uninstall/clear is allowed only for explicitly owned and authorized target; persistent shared services are not test-owned.

- Use bounded waits, cancellation and confirmed termination of owned resources; cleanup failure is a reported finding. Preserve diagnostic evidence before removing temporary state.

- Record created resources and their final state; if cleanup is impossible or user requested retention, identify exactly what remains.

## Primary sources

- https://developer.android.com/tools/adb
- https://developer.android.com/studio/run/emulator-commandline
- https://developer.android.com/training/testing/fundamentals

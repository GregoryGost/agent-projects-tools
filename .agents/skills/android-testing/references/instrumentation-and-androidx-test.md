# Instrumentation and AndroidX Test

- Check androidTest source set, runner, target package, app/test APK variant, orchestrator/arguments and dependencies. Instrumentation executes on selected Android runtime; emulator versus physical differences still apply.

- Use test-owned app data and fixtures, appropriate AndroidX Test APIs and lifecycle synchronization. Separate instrumentation context from target application context.

- Run selected Gradle connected variant task or authorized adb -s SERIAL shell am instrument with exact runner/filter; capture exit status and reported tests/failures. Zero executed tests is not a passing required suite.

- Clean up test-owned state and processes; record device/API/ABI and test/app artifact identity.

## Primary sources

- https://developer.android.com/training/testing/instrumented-tests
- https://developer.android.com/training/testing/instrumented-tests/androidx-test-libraries/runner

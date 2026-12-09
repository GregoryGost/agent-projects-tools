# Local JVM unit tests

- Use actual test source set and selected JUnit/kotlin.test runner; pure unit tests should isolate Android-dependent behavior behind meaningful boundaries. Host stubs may throw or return defaults; do not enable default-return mocks to hide dependence.

- Robolectric may model supported framework behavior when selected; verify SDK/runner and limitations. It is not ART, actual hardware or system service acceptance.

- Use deterministic fakes, controlled clock and selected coroutine tools under active Kotlin guidance. Avoid test sleeps/global state; restore dispatcher/system properties/fixtures.

- Run focused and required suite tasks with actual variant. Assert negative paths and report host environment separately from device tests.

## Primary sources

- https://developer.android.com/training/testing/local-tests
- https://developer.android.com/training/testing/local-tests/robolectric

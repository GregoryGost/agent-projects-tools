# Kotlin testing sources

Use project-selected runner, Kotlin/compiler, platform and dependency versions; current API is rolling. No framework is automatically installed or activated.
- Kotlin testing API: https://kotlinlang.org/api/core/kotlin-test/
- JVM test example: https://kotlinlang.org/docs/jvm-test-using-junit.html
- kotlinx.coroutines test API (when coroutine profile active): https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-test/ ; https://github.com/Kotlin/kotlinx.coroutines
- Android coroutine/Flow test examples (platform-specific): https://developer.android.com/kotlin/coroutines/test ; https://developer.android.com/kotlin/flow/test
- Optional third-party tools: https://junit.org/ ; https://mockk.io/ ; https://github.com/cashapp/turbine ; https://github.com/Kotlin/kotlinx-kover (verify selected versions and supported platforms).
Check scheduler, runner, source-set/variant, virtual-time/opt-in differences and actual command discovery before relying on examples. No default coverage threshold or mandatory mocking framework.

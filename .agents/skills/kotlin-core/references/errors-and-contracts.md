# Errors and contracts

Distinguish invalid caller input (require/requireNotNull), broken internal state (check/checkNotNull/error), expected domain outcomes and exceptional operational failures. Choose nullable result, typed domain result, Result<T> or exceptions according to actual caller semantics; do not replace all exceptions with a wrapper. Preserve meaningful cause, avoid leaking sensitive data, translate only at intentional boundaries. Do not swallow failures, replace them with arbitrary defaults or catch Throwable just to make a test pass. Kotlin does not enforce Java checked exceptions; verify @Throws and interop where relevant. finally must not silently replace the primary error; use suitable resource helpers and preserve suppression where supported.

runCatching catches Throwable; it is not an excuse to turn fatal failures or cancellation into normal success/failure. When coroutine materials are independently active, apply their cancellation-specific checks. Verify exception types only where part of the contract. Avoid blanket @Suppress, unchecked casts and unsupported experimental contracts. Test expected success, absence, invalid input and actual exceptional behavior separately.

Sources: https://kotlinlang.org/docs/exceptions.html ; https://kotlinlang.org/api/core/kotlin-stdlib/kotlin/run-catching.html ; https://kotlinlang.org/docs/java-to-kotlin-interop.html

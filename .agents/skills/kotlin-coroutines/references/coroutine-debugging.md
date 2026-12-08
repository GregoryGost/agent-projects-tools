# Coroutine diagnosis

Start with actual symptom and owner: blocked thread, suspended coroutine, deadlock, unexpected cancellation, unobserved exception or retained long-lived scope. Inspect source, logs, task lifetime, context/dispatcher and existing metrics; identify thread versus coroutine stack. A suspended coroutine is not necessarily a leak. Compare lifecycle before/after a reproducible scenario; check retained jobs, queued elements, subscribers and resources.

Use configured IntelliJ coroutine debugger/dumps or kotlinx-coroutines-debug DebugProbes on supported JVM environments only when authorization and the toolchain permit it. The debug agent is not supported on Android; check current support and alternatives before use. Probes/stack recovery change overhead and may require JVM instrumentation/attach; no automatic dependency, javaagent, system property or production attachment. Preserve original evidence; a debug observation does not replace normal acceptance tests. Clean up only task-owned diagnostic sessions/processes/probes according to ownership; do not uninstall shared instrumentation. Read-only specialists remain read-only.

Sources: https://kotlinlang.org/docs/coroutine-context-and-dispatchers.html ; https://kotlinlang.org/api/kotlinx.coroutines/kotlinx-coroutines-debug/ ; https://kotlinlang.org/docs/coroutines-guide.html

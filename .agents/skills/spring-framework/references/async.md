# Async methods and lifecycle

For `@Async` check the managed entry point, selected executor, rejection and caller-visible errors. A void return needs an explicit uncaught-exception policy. Avoid nested blocking on work scheduled to the same exhausted executor.

Thread-bound managers follow the executing thread. Reactive transactions use subscriber context. Keep all participating operations in the correct chain. Stop acceptance before resource shutdown and verify destruction order on failure.

# SmallRye and Spring

For SmallRye Fault Tolerance verify CDI interception versus the standalone programmatic API, supported asynchronous types, specification compatibility mode, policy order and configuration overrides. Define state reuse across invocations. In the 6.9.4 standalone integration the default offload executor uses a cached thread pool. Inspect the configured executor, metrics adapter, event loop support and admission bounds before the first use. Confirm whether timeout interrupts work and whether queued tasks still execute.

In Spring Framework 7 distinguish the core `@Retryable` and `@ConcurrencyLimit` features from the separate Spring Retry project and from SmallRye. Check activation and proxy path. Core `maxRetries` excludes the initial attempt. A concurrency limit can block the caller. For reactive retry ensure resubscription recreates the operation safely. Avoid stacking multiple policies by annotation name.

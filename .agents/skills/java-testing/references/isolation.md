# Containers and concurrency

Use the actual engine and compatible image, dynamically mapped endpoints and a readiness condition tied to the service. Scope containers to their real owner. A class extension may stop a container still referenced by a cached context. Isolate schemas, topics and consumers, including parallel workers. Check the extension's parallel support before enabling it.

Use bounded latches, barriers and controlled executors for deterministic schedules. Consider jcstress for memory-model outcomes and JMH for performance under an approved harness. Unit-test timings are poor performance thresholds.

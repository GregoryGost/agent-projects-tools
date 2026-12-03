# Performance engineering and diagnostics

Start with evidence, not the framework's published benchmark. Measure the affected application under comparable Node/Fastify versions, topology, CPU, payload, data, TLS/proxy, concurrency, logging and warmup conditions. Report throughput, latency distribution (p50/p95/p99), error/timeout rate, CPU, memory, event-loop delay and external dependency saturation as relevant. A faster response that changes validation, authorization, error or durability behavior is not a valid optimization.

## Typical bottlenecks

| Evidence | Investigate |
| --- | --- |
| High event-loop delay / CPU | Synchronous filesystem/crypto/compression, large JSON, regex, CPU loops, heavy schema validation, logging or custom serialization. |
| High latency with low CPU | DB/client pools, network, queueing, retries, upstream deadlines, locks and concurrent requests. |
| Heap/RSS grows across repeated work | Retained request data, listeners, timers, unbounded maps/cache/queues, streams, buffers, connections and native allocations. Distinguish heap from RSS. |
| Latency spikes under load | Event loop, GC, pool exhaustion, uncontrolled concurrency, logging transport, proxy buffering or backpressure. |

Use compiled stable schemas, native routing/hooks, managed connection reuse and appropriate response schemas. Avoid per-request schema compilation, plugin construction, unnecessary copying/serialization, repeated config parsing and blocking work. Apply bounded concurrency and backpressure according to the actual resource budget. Prefer streaming when it solves measured buffering costs. For genuinely CPU-bound work consider project-owned worker threads or a compatible pool such as Piscina only when justified; async functions alone do not move CPU work off the event loop.

Load shedding (@fastify/under-pressure), cache/coalescing (e.g. async-cache-dedupe), compression and extra telemetry are options, not unconditional requirements. Assess stale data, cache scope/tenant keys, invalidation, bounded memory, error handling, latency and shutdown. Choose reverse-proxy vs app compression intentionally; do not compress twice. Do not remove security/logging to win a benchmark.

## Diagnostic workflow

1. Reproduce in an authorized isolated environment; collect baseline and identify a hypothesis.
2. Use existing tools first: Node perf_hooks (monitorEventLoopDelay/eventLoopUtilization with correct units), CPU/heap profiles or Inspector, metrics, targeted traces, logs and dependency statistics. Heap snapshots can be expensive and contain sensitive data; do not collect from production without explicit authority.
3. For HTTP load, use the existing benchmark runner or autocannon if approved; define rate/connections, duration, warmup, sample size, error handling and representative request mix. Use real HTTP for network measurements, not inject; do not benchmark production or third-party endpoints without permission.
4. Implement the smallest verified improvement, rerun comparable checks, include behavior regression tests and resource cleanup. Report limitations if measurement cannot be performed.
5. Own and close only the benchmark/profiler/server processes and files started for the task; confirm observable exit/port release. Never indiscriminately kill matching processes or inspect unrelated services.

Tools to consider if selected: autocannon, Node Inspector, perf_hooks, @platformatic/flame, @fastify/under-pressure, existing APM/OpenTelemetry. Do not install tools automatically or change production config merely to profile.

Sources: [Fastify Benchmarking](https://fastify.dev/docs/latest/Guides/Benchmarking/), [Recommendations](https://fastify.dev/docs/latest/Guides/Recommendations/), [Node event loop](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop), [perf_hooks](https://nodejs.org/api/perf_hooks.html), [autocannon](https://github.com/mcollina/autocannon), [@fastify/under-pressure](https://github.com/fastify/under-pressure).

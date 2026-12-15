# Assess the cost of a C++20 change

Start with the user's workload and an observable metric. Preserve the same output, error handling, ownership and cancellation contract. Record the optimized build, compiler and standard library, relevant configuration, workload size and baseline. Use the existing approved measurement tools.

| Claim | What could defeat it? | Measurement |
| --- | --- | --- |
| A range pipeline is cheaper | Repeated transformation on dereference, lost traversal category, an extra materialization | Compare fully consumed results and an early-exit case. Count relevant calls and allocations. |
| A span removes copies | A wrapper still constructs a buffer or later copies it across an asynchronous boundary | Trace the complete data path and lifetime. Measure transferred bytes and allocations. |
| Coroutines reduce overhead | Frame allocation, long-lived captures, queueing and executor hops | Separate immediate completion from actual suspension. Compare peak live frames, throughput and latency. |
| Atomic waiting improves progress | Contention, false sharing, frequent wakeups, extra CPU or starvation | Compare realistic producer/consumer counts, CPU use and tail latency, including stop. |
| Templates, constexpr or modules improve build time | Instantiation growth, repeated evaluation, rebuild fan-out or serialized dependencies | Compare clean builds and incremental edits separately, with the same cache and parallelism policy. |

Keep results observable to the optimizer. Account for warmup, allocator state and input distribution. Compare multiple representative runs and disclose variance. Do not extrapolate throughput from an unconsumed view, assume a coroutine frame allocation is always elided, or claim lower latency from a sanitizer build.

If measurement is unavailable, state the mechanism as a hypothesis. Avoid a new benchmarking dependency, executor, cache or lock-free redesign without a demonstrated requirement and authorization.

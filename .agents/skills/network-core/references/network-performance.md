# Offloads, batching and measured performance

Measure PPS, throughput, latency distribution, drops, CPU, allocations/copies and peak memory with recorded packet sizes, directions and offloads. GRO/GSO/TSO/checksum offload can make capture buffers differ from wire packets; honor metadata and actual device capabilities. Optimize only measured bottlenecks, preserve ordering and security invariants, bound batch size and fairness. Avoid benchmarking only loopback or treating offload artifacts as malformed packets.

Use the actual project contract and version-matched [primary sources](official-sources.md).

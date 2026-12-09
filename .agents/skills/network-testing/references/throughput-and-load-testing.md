# Throughput, latency and load methodology

Use authorized iperf3 or project tools with known server/client, version, directions, TCP/UDP, rate, datagram/stream settings, duration, parallelism and CPU/offloads. Bound traffic and runtime to lab capacity; iperf3 is not arbitrary packet generator or latency benchmark. Measure throughput, PPS, loss, jitter and latency percentiles with suitable tools plus CPU/memory, drops, queue occupancy and route update cost where applicable. Record warmup/baseline/repetitions and resource contention. Compare against declared targets, not invented numbers.

Verify the actual selected version and [primary sources](official-sources.md).

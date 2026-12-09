# VPN performance and MTU

- Select TUN MTU from backend and actual encapsulation/path requirements; account for IPv4/IPv6 and protocol overhead. Do not hardcode a universal MTU or assume fragmentation behavior. Handle PMTU and packet size/error policy as supported.

- Bound queues and packet buffers; measure throughput, latency/loss, CPU, allocations, wakeups and battery with representative workloads and devices. Preserve ordering, backpressure, cancellation and ownership while optimizing.

- Batch or reuse buffers only when memory lifetime and protocol semantics allow; coordinate JNI/cgo performance when active. Do not optimize by weakening encryption, dropping required traffic or using unbounded work.

- Test path MTU changes, near-MTU packets, both families, sustained load and reconnect; compare controlled release-like measurements, document data and environment.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/topic/performance/benchmarking/benchmarking-overview

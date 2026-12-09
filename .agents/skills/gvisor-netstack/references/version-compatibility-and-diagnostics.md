# Revision compatibility and runtime evidence

Pin actual module revision and Go/toolchain compatibility; read package source, tests and API docs for that revision rather than assuming latest. Verify licensing and transitive build requirements. Measure active endpoints, packet refs/allocations, queue occupancy, goroutines, errors/drops, CPU and p95/p99 latency under specified traffic; correlate with authorized captures. Test TCP/UDP positive and denied paths, cancellation, malformed input and actual egress. Do not assert runtime isolation, speed or protocol support from a build.

Verify the actual selected version and [primary sources](official-sources.md).

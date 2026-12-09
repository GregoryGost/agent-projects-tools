# Reference path, fast path and performance

Start with correct reference path. Cached eligibility includes session, effective policy/FIB generation, next-hop/interface and flow validity. On relevant change invalidate/revalidate or go through slow path before final send; no fast path exception to mandatory protection. Netfilter flowtable and RouterOS FastTrack show why counters/hooks may be bypassed and cached route state may stale; do not copy their chain order or assume their capabilities. Measure PPS/throughput, latency percentiles, CPU/allocations/copies, peak memory, FIB lookup/update time, queue occupancy, drops, flows and recovery cost under recorded realistic traffic and route mixes.

Use the actual project contract and version-matched [primary sources](official-sources.md).

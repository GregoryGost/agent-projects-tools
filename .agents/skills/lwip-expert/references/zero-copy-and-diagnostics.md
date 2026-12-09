# Packet copies, statistics and runtime evidence

Measure pbuf allocations, MEMP exhaustion, drops, core mailbox depth, timeouts and copy costs under actual traffic. Enable allowed stats/debug assertions; don't log PAP/CHAP credentials or user payload. Prefer copying when ownership uncertain; custom zero-copy requires last-ref, DMA/cache, thread/port and native callback proof. Use authorized fuzz/negative allocation, chained packet, timer and PPP retry tests; compare resource baselines after stop.

Verify the actual selected version and [primary sources](official-sources.md).

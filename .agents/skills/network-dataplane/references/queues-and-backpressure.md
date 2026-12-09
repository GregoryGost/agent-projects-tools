# Queues, backpressure and shutdown

Specify queue unit (packets/bytes/work), budget, owner and overload action per boundary. Prevent slow control work from blocking hot path unnecessarily; preserve per-flow ordering where required. Bound work and retries, avoid unbounded pools/threads or global locks as defaults. Packet reads/writes and stream partial I/O differ. On shutdown stop ingress/production, cancel and wake I/O, reject old generation, drain only permitted work or discard/release, wait for workers, then close dependent handles. Verify repeated start/stop, overflow and failure; never close shared resources without ownership.

Use the actual project contract and version-matched [primary sources](official-sources.md).

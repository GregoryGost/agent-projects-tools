# Packet processing, MTU and batching

Use actual TUN/Bind offsets, batch limits, sizes, GRO/GSO/UDP segmentation and checksum metadata contracts. Derive tunnel MTU from outer family and overhead; no fixed universal default. Avoid buffer sharing across concurrent queues without ownership, verify errors and drops, prevent unbounded copies/goroutines. Measure realistic traffic and target offload capability; no assumption that every read represents a single wire packet.

Verify the actual selected version and [primary sources](official-sources.md).

# Packet buffers, aliasing and ownership

Record allocation origin, capacity/headroom/tailroom, valid region, immutable/shared or exclusive write contract, reference ownership and transfer outcome. A slice/view is not independent storage; pooled buffers cannot be reused until last user releases. On enqueue rejection, parse failure, send error and cancellation identify exactly who releases. Batching/offload can use different packet representations; do not assume one buffer equals one wire packet. Prefer measured safe copying over unsupported zero-copy.

Use the actual project contract and version-matched [primary sources](official-sources.md).

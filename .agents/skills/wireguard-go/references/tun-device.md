# tun.Device packet I/O

Review exact interface Read/Write batches, sizes, offset, MTU, Name/File, Events, Close and BatchSize. Upstream inspected interface makes BatchSize stable over device lifetime; verify current revision. Preserve packet lengths and headroom, don't reuse buffers retained by caller. TUN reads IP packets, not Ethernet or a stream, unless adapter contract says otherwise. Handle event closure and errors, verify FD ownership and blocking/wakeup on each target; no assumption that native File exists for custom adapters.

Verify the actual selected version and [primary sources](official-sources.md).

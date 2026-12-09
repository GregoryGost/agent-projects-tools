# Channel, FD and custom link endpoints

Choose channel/fdbased/custom endpoint by actual packet format, OS and ownership. Verify MTU/link-header length, Attach/dispatcher, WritePackets, read channel and close/wait contracts for selected revision. Distinguish raw IP and Ethernet; confirm whether link endpoint takes/retains refs on send or injection. Bound channel queues, handle blocked readers and write errors. A custom endpoint must not assume Linux FD or platform offload capability.

Verify the actual selected version and [primary sources](official-sources.md).

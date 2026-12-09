# Pools, allocation failure and limits

MEM/MEMP/PBUF_POOL and protocol-specific PCB counts depend on lwipopts and port. Estimate peak concurrent ownership and bursts, not only steady state. A receive pool used indefinitely for transmit can starve ACKs/input; choose appropriate type. Handle ERR_MEM without retry spin or leak, check pool watermarks/statistics and free pairing. Do not introduce redundant allocator or unbounded queue; measure actual target behavior.

Verify the actual selected version and [primary sources](official-sources.md).

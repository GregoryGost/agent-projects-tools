# libipsec and kernel backend boundaries

kernel-netlink/XFRM programs kernel SAs/policies, while kernel-libipsec handles traffic in userspace and commonly routes through a TUN device. Inspect libipsec init/deinit and processor/router callbacks, ownership and queues, actual platform hooks and build dependencies. Official kernel-libipsec docs warn about per-packet buffering and poor high/burst traffic suitability; do not assume kernel performance, hardware offload or complete feature parity. Handle SA lookup failure, inbound reinjection, endpoint recursion and overload safely; test on the selected backend.

Verify the actual selected version and [primary sources](official-sources.md).

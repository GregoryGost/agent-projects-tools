# Sequential and socket APIs

Determine API availability and threading. Netconn and sockets abstract raw callbacks but are not universal POSIX parity; check concurrent read/write/close, LWIP_NETCONN_FULLDUPLEX and select/poll support for actual version. The inspected opt.h requires LWIP_NETCONN_SEM_PER_THREAD for full-duplex use of a socket/netconn across threads; verify port thread-local semaphore hooks and thread init/cleanup as applicable. Do not infer safe concurrent close merely from sockets/netconn availability or from the core-locking option. Own netbuf and socket resources, preserve datagram vs stream semantics, bounded waits and error codes. Do not execute blocking sequential calls from the core thread. Test cancellation/wakeup and descriptor lifetime.

Verify the actual selected version and [primary sources](official-sources.md).

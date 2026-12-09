# Sequential and socket APIs

Determine API availability and threading. Netconn and sockets abstract raw callbacks but are not universal POSIX parity; check concurrent read/write/close, LWIP_NETCONN_FULLDUPLEX and select/poll support for actual version. Own netbuf and socket resources, preserve datagram vs stream semantics, bounded waits and error codes. Do not execute blocking sequential calls from the core thread. Test cancellation/wakeup and descriptor lifetime.

Verify the actual selected version and [primary sources](official-sources.md).

# TUN/TAP and packet-device I/O

Linux TUN carries IP packets, TAP Ethernet frames; IFF_NO_PI and negotiated vnet headers change layout. Validate actual format and MTU, multiqueue and persistence flags; a platform TUN handle need not be Linux /dev/net/tun. Specify one lifecycle owner and transfer/dup semantics per FD, blocking mode, cancellation and close. Avoid assuming a packet read or write is a byte stream; check returned packet lengths and offload metadata. Prove outer transport does not re-enter its own tunnel.

Use the actual project contract and version-matched [primary sources](official-sources.md).

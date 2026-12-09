# Build options and platform port

Record NO_SYS, LWIP_TCPIP_CORE_LOCKING, IPv4/IPv6, TCP/UDP, socket/netconn/raw, PPP_SUPPORT, PPPOL2TP_SUPPORT, memory/pool, checksum and timer flags. Defaults in opt.h are not proof of effective config. Validate sys_arch mutex/semaphore/mailbox, clock, protection and timeout conventions; check memory alignment and compiler/ABI settings. Enable debug assertions supported by actual port; don't enable all features or assume Linux semantics.

Verify the actual selected version and [primary sources](official-sources.md).

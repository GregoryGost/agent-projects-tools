# Network interface and packet I/O

Determine netif input, linkoutput, output/output_ip6, addresses, MTU, link/admin up and routing/default interface semantics. netif input success/error ownership is contract-specific; verify before free. Separate Ethernet frames from IP packets and hardware checksum flags. Install/remove netif in required core context, stop external input before destruction, invalidate callbacks and references. Link up does not prove DHCP/PPP IP ready or external connectivity.

Verify the actual selected version and [primary sources](official-sources.md).

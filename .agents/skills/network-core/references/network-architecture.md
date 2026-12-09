# Network roles and layer boundaries

Identify L2 frames, L3 packets, L4 streams/datagrams and the actual boundary (kernel, user-space library, NIC, TUN, socket). A router forwards an IP packet, a host originates/consumes it and a relay terminates one transport and originates another. Distinguish control decisions from forwarding; draw both directions and outer/inner tunnel boundaries. A successful connect is not proof of end-to-end protected forwarding. Record which component owns routing, NAT, filtering and transport reliability.

Use the actual project contract and version-matched [primary sources](official-sources.md).

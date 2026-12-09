# L3 forwarding, NAT and relay

L3 forwarding preserves transport endpoints subject to routing/NAT; a transparent TCP/UDP relay may terminate the original transport and create a separate socket. A relay needs bidirectional flow association and correct response synthesis, TCP half-close, cancellation and UDP datagram semantics; it is not general raw IP forwarding or classic NAT. ICMP, IPv6 extension headers, fragments, multicast/broadcast, arbitrary protocols may be unsupported. QUIC is UDP traffic, not TCP. Do not decrypt application TLS for route selection. Define unsupported behavior and prove policy rather than silently direct-send.

Use the actual project contract and version-matched [primary sources](official-sources.md).

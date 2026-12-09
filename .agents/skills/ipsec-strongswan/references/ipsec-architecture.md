# IPsec architecture and security associations

RFC 4301 separates security policy decisions (protect/bypass/discard) from SA state. ESP SAs are directional; an IKEv2 CHILD SA normally installs a pair. SPI plus protocol/destination/context identify SA according to backend; do not identify it solely by peer. Record selectors, algorithms, mode, lifetime, replay protection, owner, direction and installation/rollback. AH is not encryption and interacts poorly with NAT; use only explicitly selected protocols. Verify actual inbound authorization and outbound protected path.

Verify the actual selected version and [primary sources](official-sources.md).

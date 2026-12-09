# PPP phases, authentication and address readiness

PPP LCP establishes link parameters, optional auth (PAP/CHAP/MS-CHAP/EAP only if built and allowed), NCP establishes the selected network protocol (IPCP/IPv6CP as configured). IPCP can negotiate IPv4 addresses; IPv6CP negotiates interface identifiers, not a complete global IPv6 address, prefix, DNS or route configuration. Verify IPv6 link-local formation, separate applicable IPv6 address/configuration mechanisms and actual data path (RFC 5072). Auth success is not NCP or route readiness. PAP is not encryption; select auth according to peer and security policy. Separate link status/error code, negotiated addresses/DNS/MRU/MTU and actual IP data. Do not send user data before applicable policy/readiness gates.

Verify the actual selected version and [primary sources](official-sources.md).

# MTU, MSS and PMTU discovery

Distinguish link MTU, inner IP MTU, transport payload and tunnel outer overhead including optional headers, address family and variable encapsulation. Derive and verify constraints rather than prescribing 1280/1400/1500. IPv4 DF and ICMP fragmentation-needed, IPv6 PTB and source fragmentation differ; use applicable PMTUD and datagram PLPMTUD if supported. TCP MSS is payload sizing, not a universal MTU fix; RFC 9293 supersedes RFC 6691. Limit reassembly state/time and handle missing fragments. Test near-boundary and black-hole behavior in each direction and with actual encapsulation.

Use the actual project contract and version-matched [primary sources](official-sources.md).

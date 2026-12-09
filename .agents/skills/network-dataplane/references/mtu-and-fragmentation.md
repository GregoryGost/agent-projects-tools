# MTU and host/router/relay semantics

Calculate effective path/link/tunnel MTU from real encapsulation including outer address family and variable overhead. Follow relevant IPv4 DF/fragmentation, IPv6 PTB/source fragmentation, PMTUD/PLPMTUD and ICMP error propagation. Non-first fragments do not necessarily expose ports; choose actual stack reassembly or safe handling with bounded state. Only real router forwarding decrements TTL/Hop Limit; local delivery, internal pipeline stages, tunnels and generated relay packets follow their own semantics. No unconditional MSS clamping, checksum rewriting or manual fragmentation. Account for offload metadata and actual captured vs wire size.

Use the actual project contract and version-matched [primary sources](official-sources.md).

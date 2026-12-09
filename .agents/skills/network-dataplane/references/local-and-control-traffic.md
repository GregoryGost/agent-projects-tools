# Local services and control traffic

Local origin can have a separate entry path: e.g. outer VPN transport requires an authorized underlying path, a BGP peer intended inside an established VPN requires an independent in-tunnel bootstrap route, and DNS upstreams follow explicit resolver policy. Do not globally protect all sockets: an inside-VPN BGP connection must not be bypassed to the physical network. In other architectures an explicitly permitted out-of-band peer may be correct. Local delivery ends the original path; generated replies are new packets with new classification. Model bootstrap endpoint reachability before dynamic FIB readiness; failure is not license for DIRECT.

Use the actual project contract and version-matched [primary sources](official-sources.md).

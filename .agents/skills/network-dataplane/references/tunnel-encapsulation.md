# Tunnel and packet transformations

Trace inner packet to protocol engine (selector/peer check), encapsulation and encrypted outer transport, network arrival, authentication/anti-replay/decapsulation, inner policy and delivery. Define where headers/metadata change, owner and packet re-entry. Keep IKE/ESP/WireGuard/PPP state with actual engines. Check selector/AllowedIPs and route decision alignment, endpoint reachability and overhead; verify both directions, rekey and teardown. No assumption that a tunnel is always IP-over-IP, always has TUN or that decrypt success alone authorizes inner delivery.

Use the actual project contract and version-matched [primary sources](official-sources.md).

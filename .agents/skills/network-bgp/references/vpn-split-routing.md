# Dynamic routes in a VPN

Define whether control peer is inside tunnel or out-of-band and bootstrap route independent of dynamic routes. Reconcile BGP routes with OS/app FIB, tunnel selectors/AllowedIPs and excluded endpoints. Do not bypass inside-VPN peer through protected direct socket merely to solve recursion. BGP Established is not route-ready; define initial FIB readiness, withdrawal and lost peer behavior. No implicit default route, route leak or plaintext fallback. Coordinate final egress with active data-plane/platform materials.

Verify the actual selected version and [primary sources](official-sources.md).

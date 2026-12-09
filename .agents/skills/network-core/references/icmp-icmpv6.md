# ICMP, ICMPv6 and neighbor discovery

Differentiate echo, destination unreachable, time exceeded and packet-too-big/fragmentation-needed; verify quoted headers before associating errors with flows. Follow applicable rules suppressing certain error responses (e.g. error-to-error or multicast exceptions) and rate limit safely. ARP resolves IPv4 link neighbors; IPv6 NDP uses ICMPv6, including address resolution and router discovery. Do not block all ICMPv6 or assume echo success proves TCP/UDP. Handle neighbor scope, link change, stale resolution and forged messages according to the actual stack's trust boundary.

Use the actual project contract and version-matched [primary sources](official-sources.md).

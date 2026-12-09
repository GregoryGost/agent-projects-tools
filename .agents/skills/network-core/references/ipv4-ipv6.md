# IPv4 and IPv6 semantics

Validate IPv4 IHL/total length/options, IPv6 payload length/extension chain (including explicitly supported jumbograms), fragment fields and buffer size before accessing transport headers. Do not assume all packets carry L4 ports. Keep address family, scope/zone for link-local addresses, prefix length and mapped-address policy explicit. IPv6 routers do not fragment forwarded packets; IPv4 fragmentation depends on DF and path. Match actual stack behavior and RFC updates; reject unsupported or malformed inputs safely rather than reading arbitrary offsets.

Use the actual project contract and version-matched [primary sources](official-sources.md).

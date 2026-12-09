# WireGuard diagnostics and validation

Correlate redacted peer config/AllowedIPs, endpoint, last handshake, transfer counters, effective routes, TUN and outer captures. Test authenticated peer with allowed and disallowed inner source/destination, UDP loss/roaming, MTU, IPv6, key changes, shutdown. An Up event or handshake alone is not acceptance; verify real bidirectional TCP/UDP and negative egress paths where applicable. No live peer changes/captures without authorization.

Verify the actual selected version and [primary sources](official-sources.md).

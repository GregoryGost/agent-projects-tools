# DoQ and transport scope

RFC 9250 defines DNS over QUIC; use selected supported QUIC library with TLS identity, ALPN and stream/query framing contract. Do not equate it with DoH over HTTP/3. Bound streams and handshake, handle connection migration/close and deadlines per actual library. QUIC uses UDP; routing and firewall policy must cover real path. No new transport implementation merely because library supports QUIC.

Verify the actual selected version and [primary sources](official-sources.md).

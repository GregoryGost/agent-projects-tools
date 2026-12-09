# DoQ and transport scope

RFC 9250 defines DNS over QUIC; use a supported QUIC library with authenticated TLS identity and ALPN `doq`. Default destination is UDP 853 (a mutually agreed alternate port is possible, not UDP 53). Each query uses a separate client-initiated bidirectional stream; the DNS message is prefixed by a two-octet length, the sender closes its sending side with FIN after its message, and the DNS Message ID MUST be zero. Correlate by stream and verify query/response semantics; a proxy bridging another DNS transport must handle its own ID mapping. Follow the selected library's stream cancellation and error contracts. Do not equate it with DoH over HTTP/3. Bound streams and handshake, handle connection migration/close and deadlines per actual library. QUIC uses UDP; routing and firewall policy must cover real path. No new transport implementation merely because library supports QUIC.

Verify the actual selected version and [primary sources](official-sources.md).

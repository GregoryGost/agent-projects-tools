# TUN and packet processing

- Builder establishes an IP-level interface: read returns outgoing IP packets and write injects incoming packets. It is not Ethernet framing or a byte stream protocol; set and honor selected MTU, IPv4/IPv6 packet bounds and actual engine contract.

- Default FD is nonblocking; setBlocking when supported and deliberate. Use bounded buffers/queues, packet-size validation, handling of short/error reads and writes according to TUN/syscall semantics, readiness and cancellation wakeup. Avoid busy loops and unbounded per-packet allocations.

- Keep transport encryption/authentication and packet I/O separate; handle invalid packets, route policy and backpressure. Do not claim plaintext TUN capture is safe to log or store.

- Test malformed/boundary-sized packets, family handling, packet loss, backpressure, EOF/errors and stop during blocked I/O using isolated fixtures and real TUN.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/ndk/guides/jni-tips

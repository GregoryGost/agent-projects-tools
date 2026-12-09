# TCP stream and connection lifecycle

TCP provides an ordered byte stream, not message boundaries; implement application-message framing when the protocol requires it and handle partial reads/writes. A raw stream relay need not invent its own message framing. EOF is directional; half-close can preserve the opposite stream. Bound connect, handshake (if applicable), idle and write deadlines separately; a successful write only confirms local acceptance. Reuse the stack's congestion, retransmission and flow control. Do not use a fixed sleep as readiness or assume keepalive detects all failures. Test fragmented/coalesced application frames, reset, half-close, slow readers and cancellation.

Use the actual project contract and version-matched [primary sources](official-sources.md).

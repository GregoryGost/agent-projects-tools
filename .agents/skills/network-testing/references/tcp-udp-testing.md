# Transport and packet-I/O scenarios

TCP tests should cover real byte exchange, partial I/O, framing, slow consumer, reset, directional EOF/half-close and cancel during connect/read/write. UDP tests include empty datagram, loss, reordering/duplicate, truncation/oversize and peer mismatch; no false reliability guarantee. Test TUN/TAP formats, batch boundaries and ownership separately. Include reverse path and negative policy egress; bound deadlines and distinguish test client failure from service failure.

Verify the actual selected version and [primary sources](official-sources.md).

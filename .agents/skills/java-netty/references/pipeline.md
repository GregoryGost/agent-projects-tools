# Framing and flow control

Check inbound traversal and reverse outbound order, including the origin of writes. A decoder must avoid consuming an incomplete frame unless it preserves state. Validate lengths and expanded payload sizes before allocation. Test through EmbeddedChannel and actual transport when required.

Use channel writability and watermarks as signals to slow producers. Bound writes even if producers ignore them. Coordinate manual reads, offloaded ordering and executor rejection. Close channels and await graceful termination only for owned groups outside the event loop.

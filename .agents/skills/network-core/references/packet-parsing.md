# Packet parsing and binary representation

Use checked arithmetic before pointer/slice access; decode network byte order without assuming host layout, alignment or C struct packing. Validate nested header lengths, extension iteration limits, IPv4 options, L4 lengths and fragment offset; distinguish wire length, captured length and buffer capacity. Non-first fragments may lack ports. Trust parsed fields only within documented validated bounds; cap recursion and work. Include malformed short, oversized, overlapping or contradictory lengths, unknown headers and unaligned buffers in tests.

Use the actual project contract and version-matched [primary sources](official-sources.md).

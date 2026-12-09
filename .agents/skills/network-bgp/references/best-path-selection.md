# Best path, next hop and multiprotocol routing

Apply import and eligibility, resolve next hop, then selected implementation's decision process; do not promise a single vendor-independent sequence or compare MED across all peers unconditionally. Distinguish AFI/SAFI and MP_REACH/MP_UNREACH from IPv4 unicast encoding. RIB may contain multiple paths; identify the NLRI (prefix or family-specific route key), AFI/SAFI, source peer/session and ADD-PATH Path Identifier when negotiated for that direction (RFC 7911). A Path Identifier is scoped to the advertising speaker/path NLRI, not globally unique across prefixes, peers or reconnects. FIB can choose a supported multipath strategy only if specified; verify actual selected path and reachable next hop.

Verify the actual selected version and [primary sources](official-sources.md).

# DNS wire messages and validation

Validate header flags/opcode, section counts, name label/compression bounds and pointer cycles, record lengths and message framing. Prefer library parser with verified guarantees. Correlate response with transaction ID, query name/type/class, source/transport and expected security context; a matching ID alone is insufficient. Reject malformed or mismatched responses safely, bound decompression work, outstanding requests and amplification. Preserve unknown record semantics through supported APIs.

Verify the actual selected version and [primary sources](official-sources.md).

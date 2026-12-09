# DNS wire messages and validation

Validate header flags/opcode, section counts, name label/compression bounds and pointer cycles, record lengths and message framing. Prefer library parser with verified guarantees. Correlate response with the applicable transport's association, query name/type/class, expected peer and security context. For classic DNS use transaction ID plus endpoint and query checks; matching ID alone is insufficient. DoQ uses the query stream and zero DNS Message ID; DoH uses HTTP request/response association (RFC 8484 recommends ID zero). Respect the actual transport-specific ID and framing rules rather than assuming an ID uniquely identifies every transaction. Reject malformed or mismatched responses safely, bound decompression work, outstanding requests and amplification. Preserve unknown record semantics through supported APIs.

Verify the actual selected version and [primary sources](official-sources.md).

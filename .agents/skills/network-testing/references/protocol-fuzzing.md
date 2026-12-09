# Parser and routing property tests

Fuzz untrusted packet bytes, length/offset arithmetic, compression/extension loops, truncation, fragmentation and error ownership with bounded resource use and deterministic replay of minimized corpus. Model route lookup with explicit priority, overlapping prefixes and source-specific withdrawal; compare reference decisions and invariants, not implementation details. Use actual supported sanitizer/race/test tooling when independently active. Never fuzz live production endpoints without explicit scope; crashes and hangs need reproducible evidence.

Verify the actual selected version and [primary sources](official-sources.md).

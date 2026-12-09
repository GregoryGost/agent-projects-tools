# BART prefix lookup and concurrency

BART is an IP prefix trie/lookup structure, not a BGP server, RIB or best-path engine. Select actual version/table type, normalize prefix/address representation and verify LPM and exact-prefix update/delete APIs. Consult version-specific concurrent read/write or persistent update examples; do not mutate a shared table during reads unless supported. Immutable snapshots can share stored values, so nested maps/slices/pointers must also remain immutable or be replaced. Test overlapping prefixes, deletion fallback and concurrent publication.

Verify the actual selected version and [primary sources](official-sources.md).

# GoBGP embedding and API contracts

Determine major/module path, selected tag, daemon vs embedded server and gRPC/local API. Read actual generated API and server call sites for StartBgp/AddPeer/AddPath/ListPath/WatchEvent (names and shapes version-dependent). Own context cancellation, event callbacks, error propagation, server/peer lifecycle and listener endpoints. Do not assume daemon config matches embedded defaults. Restrict management/control access; no production advertisements or automatic package migration.

Verify the actual selected version and [primary sources](official-sources.md).

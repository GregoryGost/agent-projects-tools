# BGP messages, attributes and errors

OPEN negotiates version/capabilities; UPDATE carries NLRI/withdraw and attributes; KEEPALIVE maintains session; NOTIFICATION signals errors. Validate lengths, address families and attributes per actual extensions, including RFC 7606 updated error handling where applicable. AS_PATH, NEXT_HOP, LOCAL_PREF, MED, ORIGIN and communities have distinct semantics, not an arbitrary score. Don't parse unknown extensions manually when library supports them; preserve required transitive attributes per contract.

Verify the actual selected version and [primary sources](official-sources.md).

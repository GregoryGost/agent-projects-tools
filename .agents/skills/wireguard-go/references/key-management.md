# WireGuard key and configuration security

Use supported key generation/import APIs, validate key format and peer identity, store private/preshared keys in approved protected storage; no hardcoded, logged or exported secrets. Public keys identify peers, endpoints do not authenticate. Document rotation and removal, failure handling and memory lifetime without claiming zeroization guarantees from Go GC. Keep config dumps redacted and diagnostic output minimal.

Verify the actual selected version and [primary sources](official-sources.md).

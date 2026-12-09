# conn.Bind and receive functions

Open(port) reports actual bound port and receive functions, including IPv4/IPv6 as supported; port zero requests ephemeral assignment. Check selected interface Close guarantee for unblocking every ReceiveFunc, buffer/sizes/endpoints batch alignment, Send limits and endpoint parsing. Preserve UDP datagram semantics, not stream retry. Verify SetMark and optional interface binding/socket FD capabilities per platform. Test bind failure, partial creation, reopen and blocked receive shutdown; no leaked duplicate descriptors.

Verify the actual selected version and [primary sources](official-sources.md).

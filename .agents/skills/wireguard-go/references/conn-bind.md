# conn.Bind and receive functions

Open(port) reports actual bound port and receive functions, including IPv4/IPv6 as supported; port zero requests ephemeral assignment. The inspected upstream conn.Bind contract requires Close to cause all ReceiveFuncs returned by Open to return net.ErrClosed. Verify this against the selected revision and test every receive function, not just one socket; reopening must not leave stale receive loops/descriptors. Check buffer/sizes/endpoints batch alignment, BatchSize limits, Send and endpoint parsing against that revision. Preserve UDP datagram semantics, not stream retry. Verify SetMark and optional interface binding/socket FD capabilities per platform. Test bind failure, partial creation, reopen and blocked receive shutdown; no leaked duplicate descriptors.

Verify the actual selected version and [primary sources](official-sources.md).

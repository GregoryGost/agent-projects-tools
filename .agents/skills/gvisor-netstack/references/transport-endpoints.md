# Transport endpoints, gonet and readiness

Use actual tcpip.Endpoint methods and gonet adapters for selected revision, verify mapping to net.Conn/net.PacketConn behavior. Handle waiter registration, readiness race (register/check/wait pattern as required), would-block, deadlines, cancellation and unregister. Preserve TCP half-close/EOF/reset and short writes, UDP datagrams and truncation. Avoid busy loop and assuming readiness means success; close owned endpoints and stop watchers on every outcome.

Verify the actual selected version and [primary sources](official-sources.md).

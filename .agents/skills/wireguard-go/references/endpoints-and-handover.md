# Endpoint roaming and network handover

Authenticated traffic can update peer endpoint; do not learn endpoint from arbitrary untrusted datagram. Underlying route/socket/interface change may require Bind reopen or platform-specific binding. Protect eligible outer sockets from recursive TUN capture (check result on Android) and preserve endpoint route for both families. Do not protect arbitrary inside-tunnel flows. Reconcile stale network handles and queued sends; validate handover and NAT rebinding with actual peer.

Verify the actual selected version and [primary sources](official-sources.md).

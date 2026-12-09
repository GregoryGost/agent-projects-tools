# TCP forwarder request lifecycle

Read selected tcp.Forwarder and ForwarderRequest contracts. Clients must eventually call Complete(sendReset); it releases held SYN, so all required ID/option accesses must finish first. CreateEndpoint performs handshake in the documented contract; do not complete/retain request in arbitrary order or forget failure completion. Decide reject/reset vs accept according to policy and bound in-flight requests. Avoid blocking callback context indefinitely; arrange worker ownership and cancellation. Treat TCP forwarder as transport termination, not transparent raw forwarding.

Verify the actual selected version and [primary sources](official-sources.md).

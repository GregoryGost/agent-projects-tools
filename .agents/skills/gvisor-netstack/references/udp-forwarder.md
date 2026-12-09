# UDP forwarder and session handling

Read selected udp.ForwarderRequest/CreateEndpoint contract, including initial packet ownership/delivery and what happens if endpoint creation fails. Do not import TCP Complete/reset semantics into UDP. Define tuple/zone/session, permitted destination and reply association, expiry and eviction, datagram boundaries and error handling. Bound flows and queued datagrams; UDP has no handshake establishing peer delivery. Handle duplicate/empty/truncated datagrams and stop/close races.

Verify the actual selected version and [primary sources](official-sources.md).

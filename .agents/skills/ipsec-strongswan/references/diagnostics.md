# IPsec diagnostics and failure isolation

Correlate sanitized IKE notifications/identities and negotiated proposals with installed SA/selector, route and packet observations. Capture approved outer ESP/UDP and inner egress only when authorized; never dump keys. Diagnose negotiation, authentication, selector, routing, MTU and rekey separately. Check counters, replay drops and exact peer/SA generation. Exercise wrong credentials, unsupported proposal, missing route, expired SA, lost network and repeated teardown; report unobserved data paths.

Verify the actual selected version and [primary sources](official-sources.md).

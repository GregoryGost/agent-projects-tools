# Stack initialization and NIC lifecycle

Inspect selected stack.New/options, protocol factories, CreateNIC and address/route registration; handle each error and rollback partial stack initialization. Define family, local address ownership, default route and NIC scope. Enable IP forwarding only when needed and supported; promiscuous/spoofing settings require actual design justification and external policy checks. In the inspected API SetTransportProtocolHandler is initialization-only; do not change a running stack's handler to switch policy/profile. Use an explicitly owned handler state/update mechanism or a verified stack lifecycle. SetRouteTable takes ownership of its argument; never edit a slice transferred to the stack. Remove/close NICs and stack in documented order, accounting for dependent endpoints and workers. Test invalid configuration and repeated construction.

Verify the actual selected version and [primary sources](official-sources.md).

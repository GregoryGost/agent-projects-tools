# Stack initialization and NIC lifecycle

Inspect selected stack.New/options, protocol factories, CreateNIC and address/route registration; handle each error and rollback partial stack initialization. Define family, local address ownership, default route and NIC scope. Enable IP forwarding only when needed and supported; promiscuous/spoofing settings require actual design justification and external policy checks. Remove/close NICs and stack in documented order, accounting for dependent endpoints and workers. Test invalid configuration and repeated construction.

Verify the actual selected version and [primary sources](official-sources.md).

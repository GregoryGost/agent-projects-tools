# MOBIKE, DPD and network recovery

MOBIKE is an IKEv2 extension for address/path change, negotiated and backend dependent; do not apply it to IKEv1. Check underlying interface availability, endpoint updates, NAT and selector consistency. DPD action, retransmission and retry policy are distinct from transport keepalive; bound reconnect and reject stale session callbacks. On loss do not bypass protected traffic; verify actual traffic after handover. Test both supported and unsupported peer capabilities.

Verify the actual selected version and [primary sources](official-sources.md).

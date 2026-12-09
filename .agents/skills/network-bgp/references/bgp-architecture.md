# BGP architecture and session FSM

BGP exchanges reachability between speakers over TCP (normally port 179); eBGP and iBGP roles differ in policy and propagation. Identify local/peer ASN, router ID, AFI/SAFI and negotiated capabilities; TCP connected does not mean Established, and Established does not imply useful routes. Follow actual Idle/Connect/Active/OpenSent/OpenConfirm/Established behavior and negotiated hold time; use upstream FSM, not duplicate retry loops. Test invalid OPEN and loss/reconnect.

Verify the actual selected version and [primary sources](official-sources.md).

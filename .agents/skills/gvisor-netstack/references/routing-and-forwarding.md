# Route table, address and protection policy

Inspect stack route table and NIC/address selection; determine LPM, policy/next-hop and effective reachability in chosen version. Align app route actions with actual endpoint and OS socket route; stack routes are not OS routes. Promiscuous/spoofing flags are not authorization and may widen accepted traffic. In VPN context protect/bind only allowed outside sockets; verify actual physical/tunnel egress and reverse association. Define updates and old flow invalidation with active dataplane overlay.

Verify the actual selected version and [primary sources](official-sources.md).

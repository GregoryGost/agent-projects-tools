# AllowedIPs and routing integration

AllowedIPs is cryptokey routing: outbound longest-prefix peer selection, inbound source address authorization against associated peer. It does not install OS routes by itself in wireguard-go. Explicitly reconcile OS/application FIB, peer ownership, overlapping prefixes and default routes with allowed policy. Same prefix assigned to another peer changes effective ownership; inspect implementation and don't assume ECMP. Preserve endpoint reachability outside recursive tunnel, verify actual peer and inbound negative cases.

Verify the actual selected version and [primary sources](official-sources.md).

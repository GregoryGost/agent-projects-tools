# L2TP/IPsec integration boundary

L2TP carries PPP and is not IPsec encryption. RFC 3193 defines securing L2TP with IPsec; common transport-mode deployments require protecting actual L2TP control/data UDP path and negotiated selectors. Verify actual peer behavior and source/destination ports rather than assuming fixed ports after setup. Separate IKE/IPsec readiness, L2TP tunnel/session, PPP LCP/auth/NCP and observed IP readiness. On SA loss stop or gate L2TP/PPP traffic; no unprotected retry. Coordinate with lwIP only when active.

Verify the actual selected version and [primary sources](official-sources.md).

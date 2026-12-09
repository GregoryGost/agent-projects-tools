# Peer loss, graceful restart and stale paths

RFC 4724 graceful restart is negotiated and AFI/SAFI dependent; retention requires actual forwarding and stale/expiry policy. Distinguish temporary disconnect, withdrawal, End-of-RIB and reset. Do not retain stale routes indefinitely or interpret all reconnects as graceful. If route cannot safely forward, apply project failure policy rather than implicit direct fallback. Test negotiated and unsupported peers, expiry, refreshed route and lost session.

Verify the actual selected version and [primary sources](official-sources.md).

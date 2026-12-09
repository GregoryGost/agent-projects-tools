# Test cleanup and ownership

Before setup track exclusive vs shared resources and unique IDs. On success, failure, interruption or timeout stop owned traffic generators/peers/captures, drain and close handles, remove owned qdiscs/veth/namespaces/firewall rules and verify absence or expected persistence. Recheck PID/namespace identity before stop; never kill by generic name/port or delete shared routes. Retain artifacts only per approved policy. Report unresolved cleanup with exact owner/location, not fabricated success.

Verify the actual selected version and [primary sources](official-sources.md).

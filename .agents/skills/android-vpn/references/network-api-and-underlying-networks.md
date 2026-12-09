# Underlying networks and Network API

- Distinguish app default network (may be VPN), physical/candidate underlying networks and endpoint reachability. Select ConnectivityManager callback/request based on actual policy and capabilities including NOT_VPN when appropriate; INTERNET/VALIDATED are not proof of endpoint reachability.

- Use Network.bindSocket or network socket factory for selected upstream, and network-specific DNS (getAllByName) as appropriate. Bind unconnected socket before connecting and protect outer socket for app-owned VPN. Avoid bindProcessToNetwork by default; it affects future process sockets/DNS.

- setUnderlyingNetworks on Builder/active service declares actual upstream networks; it does not bind sockets or automatically implement failover. Distinguish null (system default tracking), empty (no underlying network) and explicit set per API contract. Handle loss and capability/link property changes; unregister owned callbacks.

- Test Wi-Fi/cellular transitions, multiple networks, loss, DNS resolution and changed route/MTU; verify actual path and avoid stale Network objects.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/Network
- https://developer.android.com/reference/android/net/ConnectivityManager
- https://developer.android.com/develop/connectivity/network-ops/reading-network-state

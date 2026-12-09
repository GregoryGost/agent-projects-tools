# Underlying networks and Network API

- Distinguish app default network (may be VPN), physical/candidate underlying networks and endpoint reachability. Select ConnectivityManager callback/request based on actual policy and capabilities including NOT_VPN when appropriate; INTERNET/VALIDATED are not proof of endpoint reachability.

- Use Network.bindSocket or network socket factory for selected upstream, and network-specific DNS (getAllByName) as appropriate. Bind unconnected socket before connecting and protect outer socket for app-owned VPN. Avoid bindProcessToNetwork by default; it affects future process sockets/DNS.

- Builder.setUnderlyingNetworks sets initial upstream metadata; VpnService.setUnderlyingNetworks updates it for an established VPN, returns boolean and must be checked. For explicitly network-bound upstream channels, update whenever the actual set changes; the default null follows system default, empty means no upstream, non-empty networks are ordered by preference. These APIs do not bind sockets or implement failover. Handle loss and capability/link property changes; unregister owned callbacks.

- Test Wi-Fi/cellular transitions, multiple networks, loss, DNS resolution and changed route/MTU; verify actual path and avoid stale Network objects.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/Network
- https://developer.android.com/reference/android/net/ConnectivityManager
- https://developer.android.com/develop/connectivity/network-ops/reading-network-state

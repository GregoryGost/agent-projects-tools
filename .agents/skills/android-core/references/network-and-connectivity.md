# Network and connectivity

- Use ConnectivityManager NetworkCapabilities and LinkProperties for observed network properties; connected or INTERNET is not proof of validated Internet or endpoint reachability. Distinguish app default, VPN and physical underlying networks.

- Choose registerDefaultNetworkCallback/registerNetworkCallback/requestNetwork by ownership and matching needs. Unregister the exact callback; avoid synchronous property queries inside callbacks when ordering can race; consume onCapabilitiesChanged/onLinkPropertiesChanged updates.

- Handle change/loss of network, captive portal, metering, IPv6 and permission restrictions; bind sockets/DNS to a selected Network only when required. Recheck Android local-network access rules for actual device and target; no assumption that INTERNET grants LAN access on all releases.

- Test loss, handover, denied access and endpoint failure. Never infer service success solely from a transport or connectivity flag.

## Primary sources

- https://developer.android.com/develop/connectivity/network-ops/reading-network-state
- https://developer.android.com/reference/android/net/ConnectivityManager
- https://developer.android.com/privacy-and-security/local-network-permission

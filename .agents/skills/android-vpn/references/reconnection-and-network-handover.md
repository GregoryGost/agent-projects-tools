# Reconnect and network handover

- Separate network availability, endpoint reachability, authenticated session health and desired connection. Handle onAvailable/capabilities/link properties/lost by actual network identity and generation; onLost for one network is not necessarily no network.

- Choose engine-supported migration or reconnect and protect/bind newly created sockets; invalidate stale DNS/address/network when appropriate. Use bounded retry with backoff/jitter and cancellation, reset only after meaningful recovery; distinguish permanent auth/config/permission errors.

- Ensure user stop/revoke/profile replacement cancels scheduled reconnect and in-flight work. Avoid reconnect storms on callback bursts, immediate retry loops or reconnect behind user intent.

- Test Wi-Fi→cellular→Wi-Fi, no-network interval, captive/invalid path, endpoint outage and user stop during retry; verify actual path and absence of duplicate sessions.

## Primary sources

- https://developer.android.com/reference/android/net/ConnectivityManager
- https://developer.android.com/reference/android/net/Network
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/develop/connectivity/vpn

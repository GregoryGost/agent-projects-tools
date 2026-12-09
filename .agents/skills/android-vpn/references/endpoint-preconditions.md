# Endpoint preconditions and pre-connect work

- Apply only explicitly required preconditions (e.g. endpoint discovery, reachability probe or approved authentication step). A successful ICMP probe, TCP connection or network validation does not prove VPN handshake or tunnel readiness. Do not invent a port-knocking protocol or make probes mandatory.

- Run on intended underlying network and bounded time/retry/cancellation policy; if a previous VPN exists, ensure precondition traffic obeys approved policy. Distinguish unsupported/permission-denied probes from unreachable endpoint.

- Keep endpoint validation, credential handling and success criteria explicit; do not send secrets to unverified endpoints or expose details in logs. Reject late successful precondition result after stop/profile change.

- Test precondition failure/timeout/cancel, endpoint change, unavailable LAN access and subsequent handshake failure; connection starts only when required preconditions pass.

## Primary sources

- https://developer.android.com/reference/android/net/Network
- https://developer.android.com/reference/android/net/ConnectivityManager
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/privacy-and-security/local-network-permission

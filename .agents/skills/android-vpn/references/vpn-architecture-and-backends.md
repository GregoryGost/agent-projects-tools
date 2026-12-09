# VPN architecture and backend selection

- Choose by actual feature contract. VpnService provides an IP TUN and app-owned packet/protocol engine; VpnManager provisions a platform-managed VPN profile such as Ikev2VpnProfile on supported APIs/devices. A platform VPN does not expose its TUN FD or arbitrary custom Builder routing to the app.

- Verify feature availability, authentication, supported algorithms, OS/target version, route/app policy and ability to observe session state. VpnManager may avoid the app owning a persistent tunnel worker; use only if required capabilities are supported.

- Separate profile persistence, consent, backend session owner and UI state. Do not make a native engine, WireGuard, IKEv2, L2TP, dynamic routing or pre-connect step mandatory for all VPN apps.

- Validate backend capability table against real public APIs and representative devices before implementing; identify unsupported requirements rather than inventing API access.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/reference/android/net/Ikev2VpnProfile

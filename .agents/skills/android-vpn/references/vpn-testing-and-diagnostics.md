# VPN testing and diagnostics

- Derive independent route/connection oracles from profile/backend requirements, not only UI state. Use authorized test endpoints and isolated devices: included/excluded prefix and apps, DNS/IPv6, handshake, protect failure, consent/revoke and actual underlay path.

- Cover repeated connect/disconnect, concurrent stop/start, route replacement failure, profile switch, handover, endpoint outage, Doze and always-on/lockdown where supported. Observe FD/socket/thread cleanup and stale callback rejection.

- Use targeted ADB, Logcat, supported connectivity diagnostics and controlled server-side evidence; avoid logging payloads, private keys, endpoint secrets or unrelated device data. No root/packet capture or destructive settings unless separately authorized.

- Record device/API/ABI, backend, artifact, exact scenario, expected vs actual data path and blocked checks. UI success, mock or build alone cannot prove routing/leak safety.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/tools/adb
- https://developer.android.com/tools/logcat

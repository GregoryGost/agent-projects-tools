# VPN consent and permissions

- VpnService.prepare returns an intent when the app is not prepared; null means currently prepared, not permanent permission. Treat activity-result success as a point-in-time grant; permission can change before protect/establish. Never automate or bypass user consent.

- Platform-profile consent uses VpnManager.provisionVpnProfile and its returned intent contract, not VpnService.prepare. Verify feature/API and handle SecurityException/denial/revocation.

- Declare only relevant INTERNET, service binding, FGS type and notification permissions, and actual local-network access where required. Android 17/API 37 targeting 37+ introduces ACCESS_LOCAL_NETWORK for applicable broad LAN access; consult exceptions/pickers and actual traffic path, not assume all VPN traffic is exempt.

- Test fresh install/consent denial, previous consent, another VPN taking over and revoked runtime access on selected APIs; don't log profile secrets.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/privacy-and-security/local-network-permission

# Platform IKEv2 via VpnManager

- VpnManager and Ikev2VpnProfile are API 30+ platform-managed profile APIs; verify FEATURE_IPSEC_TUNNELS and selected auth/algorithm/profile capabilities and actual target. Do not assume legacy L2TP/IKEv1 public support or application ownership of TUN/packet/route internals.

- Provision profile and handle returned consent intent, start using version-appropriate API (startProvisionedVpnProfileSession on API 33+ yields session key; older start method is not readiness). Stop/delete have distinct profile and session effects; use actual available state/events and correlate session key.

- Check profile authentication, server identity, allowed algorithms, credentials storage and error/recovery contract. Platform-managed route/bypass and metered controls are limited to public APIs; do not promise arbitrary dynamic split routing.

- Test provision/consent, authenticated data path, session state, error, stop and profile replacement on actual supported devices; no custom TUN checks when backend doesn't expose it.

## Primary sources

- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/reference/android/net/Ikev2VpnProfile
- https://developer.android.com/reference/android/net/VpnProfileState
- https://developer.android.com/reference/android/content/pm/PackageManager

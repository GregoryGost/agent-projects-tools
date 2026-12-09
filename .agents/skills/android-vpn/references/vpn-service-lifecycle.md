# VpnService lifecycle

- Declare the service with android.permission.BIND_VPN_SERVICE and android.net.VpnService intent filter and correct exported/manifest rules. Call VpnService.prepare from a suitable UI path; handle returned consent intent or already-prepared null, and re-check before connection.

- Start with authorized foreground/background entry, promote as required for actual API/target and initialize protected transport/TUN in the correct protocol order. Builder.establish may return null if not prepared/revoked or throw; no successful UI state without actual backend readiness.

- onRevoke may be called off the main thread, after the system has already deactivated the interface. Serialize with stop/connect, invalidate the session, promptly request wake/drain and close owned tunnel/transport resources. Avoid blocking UI or Binder threads; ensure the service stops (default onRevoke calls stopSelf; an override must arrange appropriate termination). A revoked interface is not a fail-closed guarantee. Do not assume onDestroy will always run. Account for system-started always-on sessions.

- Test denial, replacement by another VPN, repeated start, partial setup, stop and revoke with actual Android; ensure no stale session publishes connected.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnService.Builder

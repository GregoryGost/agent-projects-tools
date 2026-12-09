# Profile switching and configuration

- Use versioned, validated profile representation with stable identity and backend-specific capability checks; separate persisted desired profile from active session snapshot and secret storage. Never include secret material in navigation or status logs.

- On switch define product policy (stop old then start new, or supported coordinated handover). Serialize transitions, cancel old retries, release old ownership at safe point and reject stale callbacks. No parallel tunnels or silent fallback to a different profile by default.

- Validate missing/invalid/imported config and unavailable credentials; explicitly handle partial stop/start and whether rollback is permitted. Preserve traffic leak policy during transition and user-visible actual state.

- Test switching while connecting, connected, reconnecting and stopping; failed new profile, permission loss and process restore; assert actual active endpoint and resources.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/topic/architecture/ui-layer

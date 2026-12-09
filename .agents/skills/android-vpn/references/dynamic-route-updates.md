# Dynamic routes and TUN replacement

- Treat externally learned route input (including BGP only if selected) as untrusted/validated policy input. Bound prefixes, normalize, apply allowed route/import policy, ordering, freshness, withdrawals and conflict handling; do not assume dynamic routes can be applied to an existing TUN through public Builder methods.

- Builder.establish creates a new interface configuration. A successful replacement deactivates the old interface for outgoing routing; both descriptors may remain valid, drain/close old FD and start new. If creation fails the existing interface remains untouched per documented establish contract, subject to concurrent revoke/other events.

- Serialize route generation and session identity, coalesce bursts where contract allows, and define handover/rollback behavior after native engine failures. Never claim atomic end-to-end handover or fail-closed property solely from Builder; explicitly define traffic behavior during transition.

- Test route add/withdraw/overlap, burst, invalid/excessive input, replacement failure, lost permission, old callback and no unintended DNS/IPv6 bypass. A platform-managed VPN has only its public routing capabilities.

## Primary sources

- https://developer.android.com/reference/android/net/VpnService.Builder
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/develop/connectivity/vpn

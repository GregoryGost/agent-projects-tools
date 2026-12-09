# Connection state and session ownership

- Model desired state/profile separately from observed backend state and resource ownership. Use simplest explicit serialized transitions sufficient for actual concurrency: consent/preparation, connection, ready, reconnect, stopping, stopped/error as needed. No fixed names required.

- Assign generation/session token to callbacks/jobs and compare before changing state. Make repeated connect/stop idempotent and prevent overlapping resource owners; avoid holding locks across callbacks or blocking join. Reject late success after user disconnect.

- CONNECTED requires the product's actual readiness (transport handshake/data path as specified), not only service start/TUN FD. STOPPED/DISCONNECTED must reflect owned work and resources released or explicit degraded cleanup failure; do not hide active resources.

- Test connect twice, disconnect during prepare/handshake, revoke, error, profile switch and stale callback; assert transitions plus actual FD/socket/worker cleanup.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/net/VpnManager
- https://developer.android.com/topic/architecture/recommendations

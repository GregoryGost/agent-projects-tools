# Always-on VPN and lockdown

- Distinguish user/system always-on restart from lockdown (block connections without VPN) and app-defined reconnect/kill switch. Inspect actual device policy, profile support, API and user consent; do not change managed device policy or force enable without authorization.

- Support system-started lifecycle if feature is offered; handle absent profile/credentials, direct boot/locked keystore and recovery according to contract. Opt out of always-on only through documented manifest metadata if feature genuinely unsupported and authorized.

- Lockdown changes bypass/exclusion behavior; test actual system semantics for allowed/disallowed apps and both families. Do not claim app-owned TUN alone guarantees no leaks while starting/stopping or after process death.

- Test always-on startup/restart, user revocation, endpoint unavailable, no credentials and lockdown on authorized isolated device; report gaps rather than promise enforcement.

## Primary sources

- https://developer.android.com/develop/connectivity/vpn
- https://developer.android.com/reference/android/net/VpnService
- https://developer.android.com/reference/android/app/admin/DevicePolicyManager

# Certificate pinning and rotation

- Android guidance generally discourages certificate pinning because server/CA changes can break deployed clients. Add pins only with explicit threat and operational need, verified selected client and planned rotation/recovery. Pinning is not a replacement for chain/hostname validation.

- Define what is pinned, backup pins, expiry/recovery policy and rollout overlap; test certificate and key rotation before deployment. Ensure debug policy does not weaken release. Do not pin a random leaf without recovery or silently disable pins on failure.

- Different clients/native stacks may not share pinning policy; verify actual stack. Preserve documented failure semantics and user-visible connectivity diagnostics without sensitive data.

- Test current and future valid chain/pins, wrong pin, backup/rotation and expired policy behavior with controlled server; no universal pinning requirement.

## Primary sources

- https://developer.android.com/privacy-and-security/security-config
- https://developer.android.com/privacy-and-security/security-ssl

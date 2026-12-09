# Permissions and least privilege

- Review merged manifests, actual feature-to-permission mapping and target/device thresholds. Minimize requested permissions and exported components; prefer scoped APIs, user-selected documents and privacy-preserving pickers where sufficient.

- Handle grant, denial, partial grant, revoke and time-limited access. Recheck at operation point and handle SecurityException; do not automatically request broad storage, device admin, exact alarm, accessibility or battery exemptions to bypass constraints.

- Android 17/API 37 targeting 37+ enforces local-network protection for applicable access; verify actual current exceptions/pickers and broad ACCESS_LOCAL_NETWORK permission policy. Do not assume INTERNET alone covers LAN or declare/request new permission on unsupported/lower-target paths.

- Test effective release permissions and denied/revoked scenarios; record user/system consent and no unauthorized fallback.

## Primary sources

- https://developer.android.com/training/permissions/requesting
- https://developer.android.com/privacy-and-security/local-network-permission
- https://developer.android.com/privacy-and-security/risks

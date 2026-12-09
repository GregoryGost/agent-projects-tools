# Android Security critical review

Review the actual affected source/configuration, callers and final snapshot; record exact path/symbol, contract, failure sequence, consequence, correction and verification. Try to disprove findings against actual versions and callers.

- [ ] Establish the actual threat model, protected assets, trust boundaries, build variant, target/device API, data/backup flows and network stacks. Apply least privilege and verify effective merged manifest and release behavior; do not claim compliance from template activation.
- [ ] Keep secrets out of source, APK constants, logs, backups and IPC/route arguments. Select authenticated encryption, key lifecycle and recovery using supported platform APIs and proven implementations; Keystore stores/uses keys, not arbitrary secret records. No plaintext fallback when required protection fails.
- [ ] Validate every externally reachable component, caller identity/authorization, intent/URI/parcel input and delegation. Use precise permissions and exported scope; do not equate intent filters, package names, a client-supplied UID or granted runtime permission with authorization.
- [ ] Preserve TLS chain and hostname validation for actual Java/Android/native/Go stacks. Do not trust all certificates, disable hostname checks or ship debug trust anchors. Pinning only with justified threat model, compatibility, rotation and recovery; Network Security Config is not universal enforcement.
- [ ] Verify backup/restore/device transfer and key invalidation, storage isolation, secure import/export, release signing and shrinker/SDK constraints as applicable. Never add security libraries, alter device trust or migrate encrypted data without authorization.
- [ ] Use authorized targeted security checks on actual release-like configuration; report findings with threat, path, impact, minimal remediation, source and verification. Required unavailable checks are NOT VERIFIED; protect sensitive diagnostic data.

## Task-specific coverage

- [ ] Threat model and trust boundaries: Document a concrete misuse path, severity/impact, prerequisite, minimal correction and verification; no speculative finding without real exposed surface. See [reference](threat-model-and-security-boundaries.md).
- [ ] Android Keystore and key lifecycle: Test creation, encrypt/decrypt, restart, authentication denial, invalidated/missing key, rotation and backup/restore policy on relevant API/hardware. See [reference](android-keystore.md).
- [ ] Hardware-backed keys and StrongBox: Test supported and unsupported devices, policy-required failure/fallback and invalidation. Do not assert hardware-backed on emulator without real evidence. See [reference](hardware-backed-keys-and-strongbox.md).
- [ ] Secret storage and encryption: Test old/new data, tamper, missing/invalidated key, partial migration, backup/restore and process restart; do not silently reset protected user data. See [reference](secret-storage-and-encryption.md).
- [ ] Cryptography and randomness: Use known vectors where relevant, round-trip and tamper/wrong-key/nonce-lifecycle tests; success alone does not establish protocol security. See [reference](cryptography-and-randomness.md).
- [ ] Authentication and credentials: Test denial/cancel, expired session, invalidated key, logout and recovery; verify server-side access decision where applicable. See [reference](authentication-and-credentials.md).
- [ ] Permissions and least privilege: Test effective release permissions and denied/revoked scenarios; record user/system consent and no unauthorized fallback. See [reference](permissions-and-least-privilege.md).
- [ ] IPC and exported components: Test authorized/untrusted callers, malformed/missing inputs and denied permissions on release variant; no privileged production probes without authorization. See [reference](ipc-and-exported-components.md).
- [ ] Intents, PendingIntent and deep links: Test malformed, untrusted and replayed links/intents, duplicate PendingIntent and release manifest behavior. See [reference](intents-pendingintents-and-deeplinks.md).
- [ ] TLS and certificate validation: Test valid server, wrong host, untrusted/expired certificate and rotation using controlled fixtures for each actual stack; no real user traffic capture. See [reference](tls-and-certificate-validation.md).
- [ ] Network Security Config: Test valid/invalid TLS and cleartext behavior on actual release-like variant and client; inspect merged manifest/resource and debug/release separation. See [reference](network-security-config.md).
- [ ] Certificate pinning and rotation: Test current and future valid chain/pins, wrong pin, backup/rotation and expired policy behavior with controlled server; no universal pinning requirement. See [reference](certificate-pinning.md).
- [ ] Backup and restore security: Test backup/restore and device transfer on required environment with test data, missing key and reauthentication; inspect actual packaged rules and report unavailable OEM coverage. See [reference](backup-and-restore-security.md).
- [ ] Logging and sensitive data: Test representative error paths and release logs with synthetic secrets; inspect actual output and artifact retention, not just logger calls. See [reference](logging-and-sensitive-data.md).
- [ ] File and ContentProvider security: Test unauthorized caller, malformed URI/path, revoked grant, oversized input and actual release provider configuration. See [reference](file-and-content-provider-security.md).
- [ ] Secure import and export: Test malformed/truncated/oversized input, duplicate IDs, malicious paths, wrong password, cancellation and atomic rollback with synthetic data. See [reference](secure-import-and-export.md).
- [ ] WebView security: Test untrusted URL/redirect/frame, bridge misuse, file access and TLS failure in actual release-like WebView; no arbitrary browsing of user data. See [reference](webview-security.md).
- [ ] Native security boundaries: Test malformed boundary data, authentication failures, native resource cleanup and real client TLS; use supported diagnostics with synthetic data, do not expose memory dumps. See [reference](native-security-boundaries.md).
- [ ] Release and signing security: Verify release artifact and signature with selected tooling and representative runtime; no upload, key rotation or publishing without authorization. See [reference](release-and-signing-security.md).
- [ ] Security testing and MASVS: Do not root devices, alter trust stores, intercept real traffic, extract user secrets or probe external systems without separate authorization; record untested controls. See [reference](security-testing-and-masvs.md).

Report PASS, FAIL, NOT VERIFIED or not applicable per required check, with command, variant/device if relevant, artifact/snapshot and limitations. No invented gates or passing claims.

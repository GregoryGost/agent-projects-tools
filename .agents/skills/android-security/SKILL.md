---
name: android-security
description: "Use for Android threat modeling, Keystore and secrets, permissions and IPC, TLS and trust configuration, backup, secure storage, imports and release security review."
---

# Android Security

Read AGENTS.md, AGENT_PROJECT.md and actual relevant source/configuration. Apply android_security.md only when independently active. File presence, SDK/library presence or mention in a task is not activation.

## Required Dependencies

- android-core
- .agents/rules/android_core.md

Validate the complete transitive closure before use; each artifact must be independently active.

## Workflow and engineering defaults

1. Establish the actual threat model, protected assets, trust boundaries, build variant, target/device API, data/backup flows and network stacks. Apply least privilege and verify effective merged manifest and release behavior; do not claim compliance from template activation.
2. Keep secrets out of source, APK constants, logs, backups and IPC/route arguments. Select authenticated encryption, key lifecycle and recovery using supported platform APIs and proven implementations; Keystore stores/uses keys, not arbitrary secret records. No plaintext fallback when required protection fails.
3. Validate every externally reachable component, caller identity/authorization, intent/URI/parcel input and delegation. Use precise permissions and exported scope; do not equate intent filters, package names, a client-supplied UID or granted runtime permission with authorization.
4. Preserve TLS chain and hostname validation for actual Java/Android/native/Go stacks. Do not trust all certificates, disable hostname checks or ship debug trust anchors. Pinning only with justified threat model, compatibility, rotation and recovery; Network Security Config is not universal enforcement.
5. Verify backup/restore/device transfer and key invalidation, storage isolation, secure import/export, release signing and shrinker/SDK constraints as applicable. Never add security libraries, alter device trust or migrate encrypted data without authorization.
6. Use authorized targeted security checks on actual release-like configuration; report findings with threat, path, impact, minimal remediation, source and verification. Required unavailable checks are NOT VERIFIED; protect sensitive diagnostic data.

Load only relevant references. Verify disputed/version-sensitive contracts against selected primary documentation. Prefer the smallest design meeting the contract. No implicit dependencies, broad rewrites or fabricated acceptance. Preserve request routing and project ownership gates.

## Reference routing

| Task | Reference |
| --- | --- |
| Threat model and trust boundaries | references/threat-model-and-security-boundaries.md |
| Android Keystore and key lifecycle | references/android-keystore.md |
| Hardware-backed keys and StrongBox | references/hardware-backed-keys-and-strongbox.md |
| Secret storage and encryption | references/secret-storage-and-encryption.md |
| Cryptography and randomness | references/cryptography-and-randomness.md |
| Authentication and credentials | references/authentication-and-credentials.md |
| Permissions and least privilege | references/permissions-and-least-privilege.md |
| IPC and exported components | references/ipc-and-exported-components.md |
| Intents, PendingIntent and deep links | references/intents-pendingintents-and-deeplinks.md |
| TLS and certificate validation | references/tls-and-certificate-validation.md |
| Network Security Config | references/network-security-config.md |
| Certificate pinning and rotation | references/certificate-pinning.md |
| Backup and restore security | references/backup-and-restore-security.md |
| Logging and sensitive data | references/logging-and-sensitive-data.md |
| File and ContentProvider security | references/file-and-content-provider-security.md |
| Secure import and export | references/secure-import-and-export.md |
| WebView security | references/webview-security.md |
| Native security boundaries | references/native-security-boundaries.md |
| Release and signing security | references/release-and-signing-security.md |
| Security testing and MASVS | references/security-testing-and-masvs.md |
| Critical review | references/review-checklist.md |
| Version-aware primary sources | references/official-sources.md |

## Optional coordination

Coordinate with independently active android-gradle for release artifacts and dependency provenance, android-testing for platform evidence, android-ndk-jni/go-cgo/go-security for actual native/Go trust boundaries and android-vpn for VPN routing/leak policy. No particular storage, UI, transport or testing library is implied.

Report location, evidence, violated invariant, consequence, smallest correction, verification and uncertainty.

# Android Security rules

Activate only through exact android_security.md Active Rules entry, android-security Active Stack Profiles entry, or enabled Android Security Profile naming the exact pair. File presence is not activation.

## Required skills

- android-security
- android-core

Required rules (independently active):
- .agents/rules/android_core.md

Validate the complete transitive dependency closure through material_dependencies.md.

## Engineering constraints

- Establish the actual threat model, protected assets, trust boundaries, build variant, target/device API, data/backup flows and network stacks. Apply least privilege and verify effective merged manifest and release behavior; do not claim compliance from template activation.
- Keep secrets out of source, APK constants, logs, backups and IPC/route arguments. Select authenticated encryption, key lifecycle and recovery using supported platform APIs and proven implementations; Keystore stores/uses keys, not arbitrary secret records. No plaintext fallback when required protection fails.
- Validate every externally reachable component, caller identity/authorization, intent/URI/parcel input and delegation. Use precise permissions and exported scope; do not equate intent filters, package names, a client-supplied UID or granted runtime permission with authorization.
- Preserve TLS chain and hostname validation for actual Java/Android/native/Go stacks. Do not trust all certificates, disable hostname checks or ship debug trust anchors. Pinning only with justified threat model, compatibility, rotation and recovery; Network Security Config is not universal enforcement.
- Verify backup/restore/device transfer and key invalidation, storage isolation, secure import/export, release signing and shrinker/SDK constraints as applicable. Never add security libraries, alter device trust or migrate encrypted data without authorization.
- Use authorized targeted security checks on actual release-like configuration; report findings with threat, path, impact, minimal remediation, source and verification. Required unavailable checks are NOT VERIFIED; protect sensitive diagnostic data.
- Coordinate with independently active android-gradle for release artifacts and dependency provenance, android-testing for platform evidence, android-ndk-jni/go-cgo/go-security for actual native/Go trust boundaries and android-vpn for VPN routing/leak policy. No particular storage, UI, transport or testing library is implied.
- Use focused android-security references and actual project validation. Preserve request routing, ownership and independently active cross-cutting rules. No implicit activation or installations.

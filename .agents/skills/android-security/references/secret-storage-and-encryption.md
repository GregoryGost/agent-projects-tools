# Secret storage and encryption

- Classify stored data and choose minimal persistence. App-private files, SharedPreferences, DataStore and Room provide storage/isolation, not automatic cryptographic encryption. Avoid persisting secrets that do not need to survive the session.

- Where required, encrypt records with reviewed AEAD and Keystore-backed key; define format/version, unique nonce per key, authentication metadata, rotation and corruption/invalidation handling. Keep plaintext out of intermediate files and backups.

- AndroidX Security Crypto APIs including EncryptedSharedPreferences are deprecated in current releases; verify actual version and plan migration if authorized. Deprecation does not authorize replacing encrypted storage with plaintext. Maintain read compatibility, transactional migration and recoverability.

- Test old/new data, tamper, missing/invalidated key, partial migration, backup/restore and process restart; do not silently reset protected user data.

## Primary sources

- https://developer.android.com/privacy-and-security/keystore
- https://developer.android.com/privacy-and-security/cryptography
- https://developer.android.com/reference/androidx/security/crypto/EncryptedSharedPreferences
- https://developer.android.com/topic/libraries/architecture/datastore
- https://developer.android.com/training/data-storage

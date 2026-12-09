# Android Keystore and key lifecycle

- Use AndroidKeyStore-supported keys for required cryptographic operations; verify algorithm, purpose, mode, padding, authentication and API support with actual KeyGenParameterSpec/key type. Store encrypted records elsewhere, not arbitrary data in Keystore.

- Generate/import keys only according to threat and provisioning contract; define aliases/version, rotation, deletion and data re-encryption. Keys can become unavailable/invalidate after credential or biometric changes depending on policy; handle errors explicitly rather than plaintext fallback or silent data loss.

- Nonexportable key material does not prevent an authorized compromised app process from using keys. Distinguish key protection, user-auth requirement and data lifetime; don't expose decrypted values unnecessarily.

- Test creation, encrypt/decrypt, restart, authentication denial, invalidated/missing key, rotation and backup/restore policy on relevant API/hardware.

## Primary sources

- https://developer.android.com/privacy-and-security/keystore
- https://developer.android.com/reference/android/security/keystore/KeyGenParameterSpec
- https://developer.android.com/privacy-and-security/cryptography

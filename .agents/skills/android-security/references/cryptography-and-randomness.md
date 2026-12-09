# Cryptography and randomness

- Use platform-supported or reviewed cryptographic primitives with explicit algorithm/mode and key/nonce policy. Prefer authenticated encryption (e.g. AES-GCM where suitable), verified SecureRandom and correct nonce uniqueness; never use hardcoded keys, predictable seeds, ECB or unauthenticated encryption for secrets.

- Define ciphertext format/version, AAD and integrity failure behavior; authenticate before trusting plaintext or metadata. Password-derived keys require reviewed KDF/salt/cost appropriate to threat, not raw hash or reversible obfuscation.

- Verify provider, API level, hardware constraints and interoperability; do not force arbitrary provider or invent protocol. Avoid leaking error details or secrets and do not weaken security to pass tests.

- Use known vectors where relevant, round-trip and tamper/wrong-key/nonce-lifecycle tests; success alone does not establish protocol security.

## Primary sources

- https://developer.android.com/privacy-and-security/cryptography
- https://developer.android.com/privacy-and-security/keystore
- https://developer.android.com/reference/java/security/SecureRandom

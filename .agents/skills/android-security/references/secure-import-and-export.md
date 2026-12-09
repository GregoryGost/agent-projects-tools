# Secure import and export

- Treat externally supplied profile/archive/config as untrusted. Validate schema version, required fields, length/count limits, allowed algorithms/endpoints/routes and unknown fields according to contract. Do not execute embedded code, dereference arbitrary URLs or trust file extension/MIME alone.

- Use scoped user-selected URI and bounded streaming; avoid traversal, zip bombs, symlink escape and unsafe deserialization. Stage changes and commit only after validation; partial failure must not corrupt prior config.

- Define explicit inclusion/exclusion of secrets and export encryption/protection as required; never export private keys/tokens silently or persist plaintext temporary copies. Verify destination and user intent.

- Test malformed/truncated/oversized input, duplicate IDs, malicious paths, wrong password, cancellation and atomic rollback with synthetic data.

## Primary sources

- https://developer.android.com/training/data-storage/shared/documents-files
- https://developer.android.com/privacy-and-security/risks/zip-path-traversal
- https://developer.android.com/privacy-and-security/cryptography

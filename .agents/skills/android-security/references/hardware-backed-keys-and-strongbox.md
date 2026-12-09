# Hardware-backed keys and StrongBox

- Distinguish software, TEE and StrongBox-backed key security level. Check documented KeyInfo API by device level and actual key, not presence of Keystore alone; hardware capability and selected algorithm/size may differ.

- StrongBox is optional (API 28+ capability); request it only when policy requires or prefers it and handle StrongBoxUnavailableException explicitly. If hardware backing is required, fail safely rather than silently accepting weaker backing.

- For remote trust of attested keys use server-side verified attestation chain/challenge, freshness and relevant authorization claims with current official trust/revocation guidance; never trust a self-reported local flag as remote proof.

- Test supported and unsupported devices, policy-required failure/fallback and invalidation. Do not assert hardware-backed on emulator without real evidence.

## Primary sources

- https://developer.android.com/privacy-and-security/keystore
- https://developer.android.com/privacy-and-security/security-key-attestation
- https://developer.android.com/reference/android/security/keystore/KeyInfo

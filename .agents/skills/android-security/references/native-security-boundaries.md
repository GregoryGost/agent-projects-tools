# Native security boundaries

- Map JNI/C/Go/native trust boundaries and actual allocations, pointer/length/FD ownership and callback validation; managed sandbox/GC does not make native memory safe. Apply independently active native/language materials where relevant.

- Minimize plaintext key lifetime and copies, never hardcode secrets in SOs or treat obfuscation as secure storage; secure erase guarantees depend on language/runtime and must not be overstated. Do not copy Keystore keys out of their protected contract.

- Validate native TLS/crypto trust and hostname policy independently of Android Network Security Config; check library provenance, ABI and release hardening/exports. Preserve platform permissions and avoid privileged APIs.

- Test malformed boundary data, authentication failures, native resource cleanup and real client TLS; use supported diagnostics with synthetic data, do not expose memory dumps.

## Primary sources

- https://developer.android.com/ndk/guides/jni-tips
- https://developer.android.com/privacy-and-security/cryptography
- https://developer.android.com/privacy-and-security/security-config
- https://developer.android.com/ndk/guides/memory-debug

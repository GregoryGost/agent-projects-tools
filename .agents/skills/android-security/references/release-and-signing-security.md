# Release and signing security

- Inspect actual release APK/AAB/splits, merged manifest, debuggable/testOnly, permissions, backup/trust config, dependencies and embedded resources. Keep release keys/passwords outside repo/logs, separate debug/release and verify signer/update contract.

- Use authorized Gradle dependency verification and trusted repositories where configured; investigate unexpected artifacts. R8/obfuscation is not secret protection, and signing proves publisher identity/integrity under verification, not application security.

- Check SDKs, native libs and sensitive build config fields; remove development endpoints/debug trust only as authorized and do not use broad keep or disable verification. Protect mappings/symbols and CI permissions.

- Verify release artifact and signature with selected tooling and representative runtime; no upload, key rotation or publishing without authorization.

## Primary sources

- https://developer.android.com/studio/publish/app-signing
- https://developer.android.com/tools/apksigner
- https://developer.android.com/build/manage-manifests
- https://developer.android.com/topic/performance/app-optimization/enable-app-optimization

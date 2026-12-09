# APK, AAB and signing

- Distinguish APK directly installed, AAB publishing format and bundletool-generated split APKs. Verify actual delivery model and required ABI/density/language modules; a universal debug APK does not prove production splits.

- Keep debug and release signing separate; inspect signer, schemes and certificate fingerprint with selected tools, protect keystores/passwords/CI secret injection. Never disclose or generate release signing keys without authorization.

- Verify package identity, version code/name and signing compatibility with update contract. Preserve alignment/signing order (align before apksigner); do not mutate signed artifact.

- Evidence: artifact hashes, apksigner verify, bundletool validation/actual generated splits and authorized install/launch; distribution upload is a separate side effect.

## Primary sources

- https://developer.android.com/build/building-cmdline
- https://developer.android.com/studio/publish/app-signing
- https://developer.android.com/tools/bundletool
- https://developer.android.com/tools/apksigner

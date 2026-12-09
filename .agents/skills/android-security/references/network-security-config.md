# Network Security Config

- Read effective android:networkSecurityConfig and variant XML; define base/domain config, cleartext policy, trust anchors and debug-overrides intentionally. API/target defaults vary (e.g. cleartext defaults and user CA trust); inspect actual effective policy.

- Scope custom trust anchors to intended domains; debug-overrides must not apply to non-debuggable release. Avoid broad user CA trust and usesCleartextTraffic=true to fix server problems. Check nested domains and inheritance.

- Verify actual clients honor config; WebView, custom socket, native and Go stacks have different contracts and must be checked separately. Do not treat manifest policy as universal enforcement.

- Test valid/invalid TLS and cleartext behavior on actual release-like variant and client; inspect merged manifest/resource and debug/release separation.

## Primary sources

- https://developer.android.com/privacy-and-security/security-config
- https://developer.android.com/guide/topics/manifest/application-element

# TLS and certificate validation

- Inventory actual platform, Java client, WebView, native and Go TLS implementations and trust stores; verify chain, validity, hostname/server identity and negotiated protocol according to selected API/client. Network Security Config does not automatically govern arbitrary custom TLS.

- Use default validated trust and hostname verification unless an approved scoped trust policy is required; never trust-all, accept any hostname, ignore SSL errors or fall back to plaintext on TLS failure. Keep debug and release trust isolated.

- Handle certificate rotation, clock issues, expiry, network interception and server auth failure; mutual TLS keys/credentials follow Keystore and lifecycle policy. Do not include private keys in app binaries.

- Test valid server, wrong host, untrusted/expired certificate and rotation using controlled fixtures for each actual stack; no real user traffic capture.

## Primary sources

- https://developer.android.com/privacy-and-security/security-ssl
- https://developer.android.com/privacy-and-security/security-config
- https://developer.android.com/privacy-and-security/risks/unsafe-trustmanager
- https://developer.android.com/privacy-and-security/risks/unsafe-hostname

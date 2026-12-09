# Logging and sensitive data

- Identify secrets and personal/sensitive content in logs, exception messages, analytics, crash reports, dumps and native diagnostics; redact at source with safe event metadata. Never log passwords, tokens, private keys, plaintext VPN packets or full sensitive profile config.

- Verify debug and release log behavior and third-party SDK sinks, retention and sharing policy. Avoid relying on debug flags alone or masking only UI; ensure redaction before serialization or export.

- Use structured failure categories and correlation IDs that don't expose credentials; limit ADB/Logcat collection to authorized package/time and sanitize before sharing.

- Test representative error paths and release logs with synthetic secrets; inspect actual output and artifact retention, not just logger calls.

## Primary sources

- https://developer.android.com/privacy-and-security/risks/log-info-disclosure
- https://developer.android.com/tools/logcat
- https://mas.owasp.org/MASVS/

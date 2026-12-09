# Authentication and credentials

- Use selected Credential Manager, passkeys/password/federated identity or BiometricPrompt APIs per requirements and version. Keep application/server authentication separate from device unlock or local biometric gate; verify server-side authorization for sensitive operations.

- Bind authentication to actual operation and key policy when cryptographic authorization is needed; verify allowed authenticators, CryptoObject support and API differences. Handle cancellation, failure, lockout, enrollment changes and fallback explicitly.

- Protect tokens and session lifecycle, expiry, logout/revocation and refresh; don't hardcode shared application credentials in APK. Avoid collecting credentials unnecessarily or using insecure fallback.

- Test denial/cancel, expired session, invalidated key, logout and recovery; verify server-side access decision where applicable.

## Primary sources

- https://developer.android.com/identity/sign-in/credential-manager
- https://developer.android.com/identity/sign-in/biometric-auth
- https://developer.android.com/privacy-and-security/keystore

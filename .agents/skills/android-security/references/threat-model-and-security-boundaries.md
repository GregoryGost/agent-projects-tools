# Threat model and trust boundaries

- Inventory secrets, user data, profiles, credentials, signing keys and privileged operations; map app/private storage, OS services, IPC, network/backend, third-party SDKs and native boundaries. Identify plausible actors, capabilities and assets at rest/in use/in transit.

- Derive security controls and explicit residual risk from requirements; distinguish sandbox protection from protection against an unlocked/compromised/rooted device or authorized process misuse. Do not promise absolute security or introduce controls without need.

- Review actual release variant, target SDK, distribution model and backend assumptions. MASVS is an assessment framework, not automatic certification; select relevant controls and evidence.

- Document a concrete misuse path, severity/impact, prerequisite, minimal correction and verification; no speculative finding without real exposed surface.

## Primary sources

- https://developer.android.com/privacy-and-security/risks
- https://developer.android.com/privacy-and-security/security-tips
- https://mas.owasp.org/MASVS/

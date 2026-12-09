# Security testing and MASVS

- Select applicable MASVS control groups (storage, crypto, auth, network, platform, code, resilience, privacy) and corresponding MASTG tests based on threat and actual features. Do not claim a compliance level or certification from checklists alone.

- Use authorized isolated devices/test endpoints and synthetic secrets; verify negative TLS, IPC caller, permission, backup/restore, key invalidation, import and release behavior where relevant. Static checks do not replace runtime or backend authorization evidence.

- Capture exact finding, exploit prerequisite at a safe level, impacted asset, expected vs actual control, minimal fix and retest. Distinguish policy deviation, confirmed vulnerability, environment blocker and unverified hypothesis.

- Do not root devices, alter trust stores, intercept real traffic, extract user secrets or probe external systems without separate authorization; record untested controls.

## Primary sources

- https://mas.owasp.org/MASVS/
- https://mas.owasp.org/MASTG/
- https://developer.android.com/privacy-and-security/risks

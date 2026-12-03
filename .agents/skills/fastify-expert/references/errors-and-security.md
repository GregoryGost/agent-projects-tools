# Fastify error handling and security

## Errors and authorization boundaries

Use the built-in error flow and a scoped setErrorHandler when the existing public contract needs custom mapping. setNotFoundHandler handles unmatched routes; onError observes errors and is not a second response handler. Preserve Fastify validation errors, headers (e.g. authentication challenge or rate-limit information), status and documented public error schema intentionally. Fastify's default validation response is normally 400. Map known domain errors by type/code and retain cause internally; map unknown errors to a generic 5xx without stack traces, SQL, tokens, raw upstream bodies or private details. Don't blindly trust arbitrary err.statusCode/message. Test nested scope propagation, not-found, unexpected errors, validation and already-sent/stream failures separately. RFC 9457, @fastify/error and @fastify/sensible are options only if compatible with the project's contract.

Authenticate early when header/session identity is sufficient; perform permission and resource/tenant checks using verified identity and validated input. Scope auth hooks to protected routes; explicitly isolate public routes instead of URL-prefix bypasses. Authentication, resource authorization, property authorization and business constraints are distinct. Never trust resource owner/role/tenant from body or query. Use explicit write-field allowlists and filter data by authorized scope at the actual data boundary. Response schemas and CORS are not authorization. Check 401/403/404 choices against disclosure policy. Verify JWT signatures, algorithm, issuer, audience, expiry and relevant claims; decoding alone is insufficient. Use established session/cookie and password hashing mechanisms, not homemade cryptography or token/session designs.

## HTTP security and abuse

| Area | Verify |
| --- | --- |
| Proxy trust | trustProxy only for verified proxy topology/addresses/hops; test forged forwarding headers, IP/host/protocol and rate-limit key. TLS termination and direct access policy must match. |
| CORS | Explicit allowed origins/methods/headers/credentials when required; no reflected arbitrary origins for credentialed requests. Bound dynamic origin checks; avoid unsafe regex/functions. |
| CSRF and cookies | Cookie auth with applicable cross-site risk needs verified protection; Secure/HttpOnly/SameSite, signing/encryption, expiry and session storage per project policy. CORS alone is insufficient. |
| Rate limiting | Key, route scope, thresholds, failure mode, proxy trust, auth endpoints and distributed semantics. In-memory limits are per-process; shared storage only if global limits require it. |
| Parsing and DoS | Keep safe JSON poison-key behavior; bound body, multipart fields/parts/files, headers, request receipt and validation complexity. Reject untrusted schemas and dangerous regex; avoid excessive validation diagnostics. |
| HTTP desynchronization | Preserve strict parser defaults; match proxy/backend request framing and reject ambiguous/unexpected encodings. Test at a real transport boundary if relevant. |
| SSRF/proxy | Trusted upstream allowlist, redirect/DNS/egress policy as needed; do not proxy arbitrary user URLs or forward credentials across trust boundaries. |
| Secrets/logs | No credentials, full sensitive request/response bodies, stack traces or private IDs beyond authorized logging. Redact structured fields and check actual logs. |
| Dependency risk | Check exact resolved Fastify/plugins/Node versions, maintenance and advisories; report EOL/vulnerabilities; upgrade only within authorized scope. |

Optional ecosystem candidates: @fastify/jwt, @fastify/auth, @fastify/bearer-auth, @fastify/oauth2, @fastify/passport, @fastify/cookie, @fastify/session, @fastify/secure-session, @fastify/csrf-protection, @fastify/cors, @fastify/helmet, @fastify/rate-limit. Verify actual compatibility and configuration; do not enable all of them. Secure headers and cookie policies differ by public API/browser use.

## Review scenarios

Test missing/invalid identity, wrong tenant/owner/role, denied writes/fields, invalid token claims, public vs protected route scope, forged proxy headers, excessive inputs and applicable rate limiting. Verify negative responses have stable status/headers and do not disclose secrets. Check that the handler or side effect does not execute after denial. Never run abuse or load tests against shared/production infrastructure without authorization.

Sources: [Errors](https://fastify.dev/docs/latest/Reference/Errors/), [Server](https://fastify.dev/docs/latest/Reference/Server/), [OWASP API security](https://owasp.org/www-project-api-security/), [Node.js security](https://nodejs.org/en/learn/getting-started/security-best-practices), [@fastify/jwt](https://github.com/fastify/fastify-jwt), [@fastify/cors](https://github.com/fastify/fastify-cors), [@fastify/rate-limit](https://github.com/fastify/fastify-rate-limit), [@fastify/helmet](https://github.com/fastify/fastify-helmet), [@fastify/csrf-protection](https://github.com/fastify/csrf-protection), [security advisories](https://github.com/fastify/fastify/security/advisories).

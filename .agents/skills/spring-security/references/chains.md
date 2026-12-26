# Chain coverage

Distinguish servlet `SecurityFilterChain` with `HttpSecurity` from reactive `SecurityWebFilterChain` with `ServerHttpSecurity`. The first matching chain handles the request. A route outside every chain can bypass protection. Verify catch-all behavior, static paths, errors, management contexts and separate ports.

Use the Security 7 supported lambda DSL and the active path matcher model. Check CORS preflight before authentication and restrict credentialed origins. Cookies and other automatically attached credentials can require CSRF protection even without server sessions. Verify unsafe methods and login/logout behavior.

# Intents, PendingIntent and deep links

- Use explicit intents for private sensitive targets, validate external actions/extras/URI scheme/host/path and authorization. Do not forward arbitrary nested intents or allow untrusted destination/component selection; use supported redirection protections.

- Use immutable PendingIntent by default where compatible; mutable only when documented feature requires and constrain target/action/data. Consider identity, request code, update/cancel flags and reuse; no sensitive extra as sole authorization.

- Verify Android App Links domain association and actual deep-link routing; an incoming URL does not authenticate the user. Prevent unsafe file/network redirection and secret exposure through route arguments.

- Test malformed, untrusted and replayed links/intents, duplicate PendingIntent and release manifest behavior.

## Primary sources

- https://developer.android.com/privacy-and-security/risks/intent-redirection
- https://developer.android.com/privacy-and-security/risks/pending-intent
- https://developer.android.com/training/app-links

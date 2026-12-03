# Routes and HTTP semantics

- Use route shorthand or app.route with explicit method, URL, schema, hooks, handler and relevant configuration. Preserve existing route organization and naming. Verify static/parameter/wildcard precedence, trailing slash, case sensitivity, constraints, URL encoding, route prefix and generated HEAD behavior using the actual router config.
- Use path params for resource identity, query for filters/paging, headers for metadata/credentials and body for the declared representation; don't assume all clients/intermediaries accept GET bodies. Check content type, parser support and status behavior in tests.
- Set response status, headers and media type intentionally: 201/Location for creation when applicable, 204 with no representation, 202 for accepted asynchronous work, 401 with appropriate challenge, 403 for denied access, 404/409/422 according to contract. Fastify validation normally produces 400; do not silently substitute 422. Distinguish invalid method/route handling; do not assume automatic 405/Allow.
- Use request/reply, not raw server objects by default. Return typed values from async routes or return reply.code(...).send(...). Don't send twice, return an unrelated payload after sending, or expose framework/raw errors. A stream, buffer or string is handled differently from an object. Check status and content-type specific schema selection.
- Honor caching semantics (Cache-Control, ETag, Vary, conditional requests), redirects and idempotency according to the existing public contract. Idempotency for retryable mutations must be designed with persistence/concurrency semantics, not an in-memory flag assumed durable.
- Distinguish request receipt, parsing, authorization, domain errors and upstream failures. Do not infer identity or permissions from user-supplied params or forwarding headers.
- Version/host constraints require matching headers and cache keys; if versioning by Accept-Version, examine the documented Vary requirement and actual proxy behavior.
- Use reply.hijack/raw only for a verified transport requirement; document which serialization/hooks/error/timeout behavior is bypassed and who owns write/close/cancellation. Do not assume every hook is bypassed. Test real wire behavior when appropriate.
- Middleware compatibility adapters are optional; prefer native hooks for Fastify-aware request/reply behavior.

## Example: one response with intentional status

```ts
import type { FastifyPluginAsync } from 'fastify'

export const statusRoutes: FastifyPluginAsync = async (app) => {
  app.get('/status', {
    schema: {
      response: {
        200: {
          type: 'object',
          required: ['status'],
          properties: { status: { type: 'string', enum: ['available'] } }
        }
      }
    }
  }, async () => ({ status: 'available' }))
}
```

This is a route example, not a required health endpoint or readiness policy.

Review actual URL/method, request data, status, headers, response bytes, auth, cache isolation, invalid paths/inputs and upstream failures. Check callers and docs before altering a public contract.

Sources: [Routes](https://fastify.dev/docs/latest/Reference/Routes/), [Request](https://fastify.dev/docs/latest/Reference/Request/), [Reply](https://fastify.dev/docs/latest/Reference/Reply/), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110).

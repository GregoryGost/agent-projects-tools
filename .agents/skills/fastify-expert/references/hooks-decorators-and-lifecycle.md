# Hooks, decorators and lifecycle

## Request phase selection

| Phase | Appropriate work and limits |
| --- | --- |
| onRequest | Early policy/identity based on headers or connection; parsed body is unavailable. |
| preParsing | Transform incoming stream only when needed; preserve size/length accounting (including receivedEncodedLength on replacement streams where required by the installed API) and propagate stream errors. |
| preValidation | Normalize parsed input deliberately before schema checks; do not assume validated types yet. |
| preHandler | Async business or resource-level checks requiring validated input; stop after a denied response. |
| handler | Translate HTTP to domain operations and return/send one response. |
| preSerialization | Transform eligible response values; not called for every payload type (e.g. string, buffer, stream, null). |
| onSend | Final headers or allowed payload transformation; preserve status/content length/encoding correctness. |
| onResponse | Observe completion; response already sent, no second response. |
| onError / onTimeout / onRequestAbort | Error/timeout/abort observation and owned resource handling; not a universal catch-all or place to send again. |

Use scoped hooks for common auth or policy and route hooks for specific constraints. Verify inherited/route-level order; do not infer scope from file names. onRoute/onRegister are registration-time hooks, not request hooks. onReady runs after registration before readiness and cannot add routes/hooks; onListen only runs for actual listen and errors there are logged/ignored in documented versions. Required dependencies must be initialized before the application accepts traffic, not in onListen.

## Completion and state

Choose callback or Promise APIs; never combine done with async/await. For async handlers use return of a value or return reply.send(...) (including early replies); when sending outside the promise chain follow the documented return/await reply pattern. For async hooks return reply when early sending requires it; ensure the handler is not reached. In callback hooks that send early do not also call done. Do not swallow rejected promises or use detached async work for request-required operations.

Decorate shapes before use; initialize request-local mutable data separately. Fastify v5 rejects reference-type initial values in request/reply decorators. Use null/primitive initial values matching the intended field shape, then assign per request.

```ts
import type { FastifyPluginAsync } from 'fastify'

interface RequestContext {
  labels: string[]
}

declare module 'fastify' {
  interface FastifyRequest {
    requestContext?: RequestContext | null
  }
}

export const requestContextPlugin: FastifyPluginAsync = async (app) => {
  app.decorateRequest('requestContext', null)
  app.addHook('onRequest', async (request) => {
    request.requestContext = { labels: [] }
  })
  // Routes registered here (or in descendant plugins) see this decorator and hook.
  app.get('/context', {
    schema: {
      response: {
        200: {
          type: 'object',
          required: ['labelCount'],
          properties: { labelCount: { type: 'integer', minimum: 0 } }
        }
      }
    }
  }, async (request) => {
    if (!request.requestContext) {
      throw new Error('Request context was not initialized')
    }
    return { labelCount: request.requestContext.labels.length }
  })
}
```

The augmentation is global at compile time but the decorator is scoped at runtime. The optional property models absence in contexts without the decorator; null models initialization before the hook. Check the invariant in a consuming route rather than masking missing setup with a default value. Register request-context setup and consuming routes inside the same encapsulated plugin or its descendants, as illustrated. A plain register of the setup plugin followed by register of a sibling route plugin does not share the decorator/hook. If a capability really must be shared, install it in the parent scope (or intentionally use fastify-plugin) before registering consumers. Narrow null/missing cases where relevant. The example's route only illustrates visibility, not a required endpoint. Use normal functions when relying on Fastify's this binding (arrow functions capture lexical this). Async instance decorations should be initialized in an awaited plugin, not passed as an unready promise accidentally.

## Review and tests

Test early auth denial with a handler spy or observable side effect; test concurrent request contexts for state leakage; test sibling visibility, missing decorator/provider, error mapping and hooks that send. Keep asynchronous teardown coordinated with deployment-and-resource-lifecycle.md. Do not confuse onResponse with durable background processing.

Sources: [Hooks](https://fastify.dev/docs/latest/Reference/Hooks/), [Lifecycle](https://fastify.dev/docs/latest/Reference/Lifecycle/), [Decorators](https://fastify.dev/docs/latest/Reference/Decorators/), [Reply](https://fastify.dev/docs/latest/Reference/Reply/).

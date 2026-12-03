# Fastify testing and review

## Select the narrowest sufficient boundary

| Scope | Preferred evidence |
| --- | --- |
| Pure domain behavior | Unit tests without a server. |
| Route/plugin/schema/hook/error behavior | Real Fastify application or scoped plugin with inject. |
| Database/queue/client semantics | Integration with isolated real dependency if its behavior is being tested; contract-faithful fake only outside that scope. |
| Network/TLS/HTTP2/proxy, streaming, cancellation, onListen, real process shutdown | Real socket/process and appropriate protocol client. |
| Generated OpenAPI | Structural spec checks plus actual HTTP/inject response assertions. |
| Performance | Controlled real HTTP benchmarks/profiles; compare baseline and regression tests. |

inject loads registered plugins and simulates HTTP without opening a listening port. It is not proof of TCP/TLS/HTTP2, socket timeout, real network backpressure, proxy or process behavior; onListen does not execute with inject or ready. Use the same composition as runtime unless deliberately isolating a plugin; don't mock the Fastify layer under test. Choose existing node:test, Jest, Vitest or another declared runner, without automatic installation. Use TypeScript tests and independent type-check; apply generic Jest or Node.js service E2E materials only when independently active.

## Illustrative node:test fixture (Fastify-only dependency)

```ts
import assert from 'node:assert/strict'
import { test } from 'node:test'
import Fastify from 'fastify'

function buildApp() {
  const app = Fastify()
  app.get<{ Querystring: { term: string } }>('/search', {
    schema: {
      querystring: {
        type: 'object',
        required: ['term'],
        properties: { term: { type: 'string', minLength: 1 } }
      },
      response: {
        200: {
          type: 'object',
          required: ['term'],
          properties: { term: { type: 'string' } }
        }
      }
    }
  }, async (request) => ({ term: request.query.term }))
  return app
}

test('search validates its HTTP contract', async (t) => {
  const app = buildApp()
  t.after(() => app.close())

  const success = await app.inject({ method: 'GET', url: '/search?term=book' })
  assert.equal(success.statusCode, 200)
  assert.deepEqual(success.json(), { term: 'book' })

  const failure = await app.inject({ method: 'GET', url: '/search' })
  assert.equal(failure.statusCode, 400)
})
```

In a real project import the actual application factory, not a duplicate production route in a test. Register cleanup before operations that may fail. For real-network tests bind a local/ephemeral port (port 0 when supported), await readiness/listen, get the actual address and close clients/streams then the app. Avoid fixed sleeps and global mutable fixtures. Isolate DB state, ports, environment, temporary files, queues and secrets; no destructive tests on shared systems. On setup/partial boot failure close acquired resources or use explicit rollback; report if cleanup itself fails.

## Review checklist (apply relevant cases, not mandatory feature additions)

- [ ] Exact profile activation, required TypeScript pair, resolved Node/Fastify/plugin versions, effective commands and compiler config verified.
- [ ] Actual plugin graph, registration order, scoped decorators/hooks/schema visibility and route prefixes correct; boot failure detectable; no unnecessary fastify-plugin wrapping.
- [ ] TypeScript and runtime contracts agree, no unsafe casts or unvalidated inputs; provider scope and custom compilers verified.
- [ ] Valid/missing/invalid/null/coerced/extra fields, limits and content types tested where relevant; no accidental semantic changes through Ajv.
- [ ] Status, headers, media type and real output match intended schema; sensitive fields not disclosed, including errors and custom/raw serializers.
- [ ] Auth denies unauthorized requests before side effects; per-resource/tenant and field authorization, public route isolation, proxy trust, CORS/cookie/abuse controls checked as applicable.
- [ ] Completion model and early reply correct, no duplicate send, shared request state, detached required work or premature resource closure.
- [ ] Dynamic OpenAPI registration, spec accuracy/exposure, status/errors and runtime enforcement checked where selected.
- [ ] Startup, failure, cancellation, deadlines, drain, owned resource cleanup and repeated test runs covered as relevant; inspect actual process/port release when available.
- [ ] WS/SSE/multipart/proxy/HTTP2 behavior verified at suitable boundary when touched; no leaked listeners, streams or timers.
- [ ] Changes are minimal and grounded; new dependency/architecture/security/telemetry changes justified, no unrelated migrations.
- [ ] Test assertions exercise the changed behavior and failure modes; project type-check/test/lint/build and contract checks run or reported with limitations.

Do not turn this checklist into permission to add unrelated features or run unauthorized commands. Report observed evidence, not a presumed passing test. A unit/inject check is not a network/E2E check; absence of failures is not proof of full production compatibility.

Sources: [Fastify Testing](https://fastify.dev/docs/latest/Guides/Testing/), [Hooks](https://fastify.dev/docs/latest/Reference/Hooks/), [light-my-request](https://github.com/fastify/light-my-request), [node:test](https://nodejs.org/api/test.html), [official demo tests](https://github.com/fastify/demo/tree/main/test).

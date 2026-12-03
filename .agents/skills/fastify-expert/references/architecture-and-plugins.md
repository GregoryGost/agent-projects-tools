# Composition, plugins and encapsulation

## Choose boundaries deliberately

Build one application composition root with dependency configuration and registration; keep listen and process signal handling outside it. Use feature plugins to group routes with their schemas, policy and shared hooks. A small route may remain a small route; introduce service/repository abstractions only for actual domain logic, reuse, persistence or isolation. Keep domain types free of Fastify request/reply when transport is not part of the domain.

The register tree is a scope tree, not simply a list of imports. Descendants inherit visible parent decorations, hooks and schemas; parents and unrelated siblings do not see private child decorations. Registration order matters; a dependent plugin must load after its provider in a visible context. Use fastify-plugin for shared capabilities intentionally: it normally suppresses encapsulation, can declare a name/Fastify range/dependencies/decorator requirements, and can preserve encapsulation via its supported options. Wrapping route plugins blindly can alter prefix and scope behavior. Keep unrelated auth policies out of the parent scope.

## Example: scoped route composition

Illustrative TypeScript using only Fastify; the injected lookup is a simple stand-in for an existing service. Module resolution and export conventions follow the target project.

```ts
import Fastify, { type FastifyPluginAsync } from 'fastify'

interface Item {
  id: string
}

interface ItemRoutesOptions {
  findItem: (id: string) => Promise<Item | undefined>
}

const itemRoutes: FastifyPluginAsync<ItemRoutesOptions> = async (app, opts) => {
  app.get<{ Params: { id: string } }>('/:id', {
    schema: {
      params: {
        type: 'object',
        required: ['id'],
        properties: { id: { type: 'string', minLength: 1 } }
      },
      response: {
        200: {
          type: 'object',
          required: ['id'],
          properties: { id: { type: 'string' } }
        },
        404: {
          type: 'object',
          required: ['message'],
          properties: { message: { type: 'string' } }
        }
      }
    }
  }, async (request, reply) => {
    const item = await opts.findItem(request.params.id)
    if (!item) return reply.code(404).send({ message: 'Not found' })
    return { id: item.id }
  })
}

export function buildApp(findItem: ItemRoutesOptions['findItem']) {
  const app = Fastify()
  app.register(itemRoutes, { prefix: '/items', findItem })
  return app
}
```

This example does not dictate public auth, config, logging or folder policy. Apply those project contracts when building a real endpoint. Use plugin options for local dependencies or shared decorators when multiple scopes legitimately need a common resource. Avoid service locator lookups on every request.

## Registration review

- Trace dependency provider, registration order, scope, plugin name and version; detect duplicate registration/resource creation.
- Verify boot failures from missing dependencies, invalid options and plugin timeouts are surfaced. Do not catch and continue with a partially configured protected route.
- Use ready/inject to observe the real boot sequence; use printRoutes/printPlugins only as diagnostics after readiness (do not parse human-formatted output as a stable interface). Assert behavior and visibility in tests.
- For existing @fastify/autoload, inspect directory mapping, file filter/extension (source vs build), dirNameRoutePrefix, autoHooks/cascadeHooks and plugin metadata; do not register the same modules manually and automatically. Verify build artifacts and route prefixes in the actual runtime.
- Prefer native hooks/plugins over Express middleware adapters. If already selected, inspect compatibility, raw request/reply timing and scope; middleware is not automatically equivalent to Fastify hooks.

Sources: [Plugins](https://fastify.dev/docs/latest/Reference/Plugins/), [Encapsulation](https://fastify.dev/docs/latest/Reference/Encapsulation/), [plugin guide](https://fastify.dev/docs/latest/Guides/Plugins-Guide/), [fastify-plugin](https://github.com/fastify/fastify-plugin), [autoload](https://github.com/fastify/fastify-autoload), [middleware](https://fastify.dev/docs/latest/Reference/Middleware/).

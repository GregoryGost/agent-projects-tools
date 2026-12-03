# Fastify TypeScript and type providers

The portable profile requires TypeScript source for application, plugins, hooks, schemas and tests. The active typescript-core pair owns general language conventions. Use the actual Fastify built-in declarations and project compiler/runtime; do not install redundant @types/fastify or create local copies of framework interfaces. Preserve ESM/CommonJS, import extensions, build output and tsconfig. .ts is typical; .mts/.cts are valid when the module policy requires them.

## Choose a schema/type strategy

| Strategy | Considerations |
| --- | --- |
| Native route generics | No extra provider; explicitly align Body, Params, Querystring, Headers and Reply with runtime schemas and test drift. |
| @fastify/type-provider-typebox | Candidate for new schema-first APIs; verify provider major and matching typebox or @sinclair/typebox package, since imports and APIs vary by generation. |
| @fastify/type-provider-json-schema-to-ts | Infer literal JSON Schema; preserve literal types (e.g. as const) and verify supported references/keywords. |
| Zod provider | Verify the actual installed package and compatible Zod version, validator/serializer compilers and OpenAPI transform. Current official documentation uses @fastify/type-provider-zod; existing projects may use fastify-type-provider-zod from an earlier/community release. Verify the installed package/import and compatibility; do not replace a working provider based on latest docs. |

Choose the existing provider unless a migration is separately authorized. Inference is compile-time only. TypeBox/JSON Schema providers do not by themselves change validation or serialization; Zod integration requires the documented compiler wiring. Custom compiler semantics may differ from Ajv. Type-provider context does not propagate globally; remap the instance within each plugin or use the provider's correctly parameterized plugin type. Do not ignore the return value of withTypeProvider or cast a default instance into a typed instance to silence errors. Validator and serializer schemas/types are distinct in v5. Test actual input/output, including transformations/defaults, not just inferred types.

## Native generics example

```ts
import type { FastifyPluginAsync } from 'fastify'

interface SearchQuery {
  term: string
}

export const searchRoutes: FastifyPluginAsync = async (app) => {
  app.get<{ Querystring: SearchQuery; Reply: { term: string } }>('/search', {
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
}
```

If using a provider, obtain the typed instance inside the plugin (e.g. app.withTypeProvider<JsonSchemaToTsProvider>() with the installed provider type) and register the schema on that instance. Prefer inferred route types to duplicate interfaces where inference is reliable. Use status-keyed Reply types for distinct response shapes. FastifyPluginAsync/FastifyPluginCallback and typed options express plugin contracts; don't mix completion styles.

## Decorator typing and execution

Augment FastifyInstance, FastifyRequest or FastifyReply in a declaration module included by tsconfig. Match nullable initialization and actual runtime visibility. Declaration merging is global and cannot prove registration or encapsulation. When a decorator exists only in some contexts, model possible absence in the global declaration (e.g. optional property or undefined), narrow it in consumers, and verify dependencies at startup when applicable. Do not mask a missing required decoration with a default that hides a wiring error. Avoid broad any, double assertions or custom ambient declarations to hide missing versions; a compatibility workaround requires verified declarations/runtime evidence.

Use the declared type-check command as a separate check even when tsx/native stripping executes successfully. Native Node.js type stripping is version-dependent, does not type-check, does not honor arbitrary tsconfig transformations or aliases, and has syntax/module limitations. Check actual Node.js docs and test runner support; don't force native stripping, ESM, a new compiler or import.meta.dirname. Keep emitted JS generated from source, not a second hand-maintained implementation. Preserve declaration output/package exports only if the project publishes a plugin.

Sources: [Fastify TypeScript](https://fastify.dev/docs/latest/Reference/TypeScript/), [Type Providers](https://fastify.dev/docs/latest/Reference/Type-Providers/), [TypeBox provider](https://github.com/fastify/fastify-type-provider-typebox), [JSON Schema provider](https://github.com/fastify/fastify-type-provider-json-schema-to-ts), [current Zod provider](https://github.com/fastify/fastify-type-provider-zod), [earlier/community Zod provider](https://github.com/turkerdev/fastify-type-provider-zod), [Node.js TypeScript](https://nodejs.org/api/typescript.html).

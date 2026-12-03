# OpenAPI, API contracts and documentation

When API documentation is part of the project contract, use the existing generator and document UI. @fastify/swagger supports dynamic generation from routes and static specifications; dynamic registration must occur before routes in a scope that sees them. Wait for ready before reading the generated document. @fastify/swagger-ui and @scalar/fastify-api-reference are UI options, not mandatory dependencies or substitutes for the generator. Inspect exact version compatibility, documented integration/transform and UI assets; obey local/offline asset or CSP policy when declared. Do not expose a UI publicly merely because the package is installed. Scalar's current plugin is ESM; verify import interoperability in CommonJS projects. It may register its own OpenAPI JSON/YAML endpoints and supports route hooks in documented versions. Protect or disable both document and UI endpoints as required; verify the actual routes rather than assuming UI authentication protects the spec.

## Contract and schema review

- Identify spec version (Swagger 2/OpenAPI 3.x) and supported generator/provider features. Do not assume latest OpenAPI syntax works on all releases. Separate runtime schema dialect from the generated spec.
- Align method, path, operation ID, tags, summary, descriptions, parameter requiredness, content types, formats, enums, examples, defaults, nullable vs missing, pagination, status and error representations. Give API consumers meaningful field descriptions per project convention.
- Register shared schema IDs before use, check $ref visibility and generated references; verify all relevant operations are discovered despite autoload/encapsulation and hide/transform options. Check generated docs after ready.
- For Zod/other custom providers check both compiler and document transform; ensure input/output transformations are represented correctly. Never assume a provider's TS inference proves the OpenAPI contract.
- OpenAPI security definitions express requirements, not enforcement. Test runtime authentication/authorization including route-specific policies and unauthenticated exceptions. Define whether spec/UI are public, protected or disabled; avoid exposing internal routes, real tokens, secrets, internal network names or confidential examples.
- If the code-comment-quality pair is independently active, schema descriptions do not replace required source documentation of authored declarations. This skill does not activate that pair.

## Verification

With the actual app composition, compare expected routes, operations, request/response fields, status codes, security declarations and media types against the generated (or static) spec. Use structural assertions or existing approved diff tooling, not just snapshot regeneration. Verify representative real HTTP/inject responses including errors, content negotiation, unknown fields and auth. UI rendering is a separate check when in scope. For breaking changes identify consumers and migration/versioning policy before edits; do not silently regenerate clients or change public status/field names.

Example assertion, with an existing configured @fastify/swagger instance (not an instruction to install it):

```ts
import assert from 'node:assert/strict'
import type { FastifyInstance } from 'fastify'
import type {} from '@fastify/swagger'

export async function assertItemsDocumentation(app: FastifyInstance) {
  await app.ready()
  const document = app.swagger()
  assert.ok(document.paths?.['/items']?.get)
}
```

The test caller owns app.close(); verify generator typings and document shape for the installed version. A route's presence alone does not establish contract correctness.

Sources: [@fastify/swagger](https://github.com/fastify/fastify-swagger), [@fastify/swagger-ui](https://github.com/fastify/fastify-swagger-ui), [Scalar Fastify integration](https://scalar.com/products/api-references/integrations/fastify), [OpenAPI](https://spec.openapis.org/oas/latest.html).

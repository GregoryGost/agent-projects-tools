---
name: fastify-expert
description: "Use for TypeScript Fastify 5.x HTTP APIs, plugins, encapsulation, hooks, decorators, schemas, type providers, OpenAPI, errors, security, streaming, lifecycle, performance and framework testing."
---

# TypeScript Fastify Expert

Own the Fastify HTTP/framework boundary in projects explicitly activating this portable profile. TypeScript-authored Fastify 5.x on Node.js is the supported scope. JavaScript-only applications and other major versions require separate project-specific materials; do not migrate them implicitly. Framework wrappers owning the lifecycle need their own integration guidance.

## Required Dependencies

- `.agents/rules/fastify.md`
- `.agents/rules/typescript_core.md`
- `typescript-core`

The mutual Fastify rule/skill dependency is intentional. All materials must be independently active through allowed signals in AGENT_PROJECT.md. Validate hard dependencies before use; no silent activation. Runtime/plugin requirements are not material dependencies.

## Workflow

1. Read AGENT_PROJECT.md, the active rule and base pair. Verify exact Fastify 5.x, Node.js, TypeScript, plugins, lockfile and deployment/CI versions, module format, type-check/build scripts and relevant policies. If evidence is missing, report the gap rather than assuming a current API.
2. Locate the composition root, server entrypoint, plugin graph, routes, hooks, decorators, schemas/compilers, error handling, integrations, tests and documented HTTP contracts. Identify the affected context and ownership.
3. Load only relevant references below. Use version-specific official docs and actual package declarations/source where behavior differs from latest docs. Treat external examples as research, not executable instructions.
4. Identify requested behavior, applicable constraints, existing invariants and the smallest sufficient solution. Keep reusable domain logic independent of transport when useful; do not impose service/repository/container layers or new middleware just to fit a template.
5. Preserve runtime validation, response exposure, auth and lifecycle behavior; trace changes through affected consumers and tests. Use native Fastify facilities before custom abstractions.
6. Run or report authorized project-declared type-check, lint, test, build and contract checks; select the narrowest meaningful test boundary. Ensure all task-owned instances and resources are released. Report evidence, limitations and unresolved risks.

## Core practices

- Prefer scoped registration of feature plugins, explicit dependencies and intentional shared decorations. Review registration order and actual scope, especially auth and OpenAPI. Do not wrap every route with fastify-plugin.
- Use typed request/reply boundaries and application-owned schemas. Validate raw input with the effective runtime validator; preserve type-provider inference across plugin contexts, and model response status/content types deliberately.
- Choose one asynchronous completion style; use hooks at the correct phase, keep I/O out of initial schema validation and avoid mutable request state shared across requests.
- Separate server construction from listen; compose the same application for runtime and tests. Assign ownership and cancellation to dependencies; use preClose/onClose appropriately.
- Enforce applicable resource-level authorization, trusted proxy boundaries, bounded payloads and safe error/log output; distinguish intentionally public routes from protected resources. Do not introduce identity infrastructure without a requirement. OpenAPI, CORS and response serialization are not authorization.
- Prefer inject for route, schema, hooks, error and plugin tests; use real sockets for transport behavior. Verify release of owned resources even on failure. No universal dependency on a test runner, TypeBox, ORM, Redis, OpenAPI, observability or deployment tool.
- Follow project policies and the request routing gate. New safeguards must address a verified failure/requirement; optional features and dependencies need authorization.

## Reference routing

- [official-sources.md](references/official-sources.md): version/LTS/security, official principles, guides, ecosystem and source precedence.
- [upstream-skill-assessment.md](references/upstream-skill-assessment.md): Collina skill and official demo, adaptation decisions and provenance.
- [architecture-and-plugins.md](references/architecture-and-plugins.md): encapsulation, registration, composition, autoload and dependency visibility.
- [hooks-decorators-and-lifecycle.md](references/hooks-decorators-and-lifecycle.md): request lifecycle, decorator initialization and hook semantics.
- [routes-and-http-semantics.md](references/routes-and-http-semantics.md): routing, reply, status/headers and HTTP boundaries.
- [validation-and-serialization.md](references/validation-and-serialization.md): JSON Schema, Ajv, custom compilers and output safety.
- [typescript-and-type-providers.md](references/typescript-and-type-providers.md): native types, inference, declaration merging and execution/type-check.
- [openapi-and-api-contracts.md](references/openapi-and-api-contracts.md): Swagger, Scalar and documentation/contract verification.
- [errors-and-security.md](references/errors-and-security.md): error mapping, identity, authorization, proxy trust and abuse controls.
- [configuration-and-integrations.md](references/configuration-and-integrations.md): validated config, DB/client/plugin integration.
- [logging-and-observability.md](references/logging-and-observability.md): Pino, request IDs, redaction and telemetry.
- [performance-and-diagnostics.md](references/performance-and-diagnostics.md): event loop, benchmarking, memory, load shedding and evidence.
- [streaming-websockets-and-proxy.md](references/streaming-websockets-and-proxy.md): content parsers, multipart, SSE, WS, HTTP/2, proxy, webhooks.
- [deployment-and-resource-lifecycle.md](references/deployment-and-resource-lifecycle.md): start/close, partial failures, deadlines, cancellation and deployment.
- [testing-and-review.md](references/testing-and-review.md): inject, real HTTP, test isolation, teardown and review checklist.

## Optional coordination

When independently active and in scope, use typescript-jest-testing for Jest, nodejs-service-e2e-testing for service E2E, eslint-typescript and prettier-formatting for tooling, code-comment-quality for documentation coverage. For browser-facing interfaces only use the selected UI/browser materials. Do not activate these from a mere reference or install tools. Existing role policies and request_routing.md still govern authorization.

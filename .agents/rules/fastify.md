# TypeScript Fastify rules

Apply only to TypeScript-authored Fastify 5.x projects, activated through the exact `fastify.md` Active Rules entry, the `fastify` Active Stack Profile, or the enabled TypeScript Fastify Profile naming the exact rule/skill pair. The skill and base pair must also be active. A framework mention, installed package, or file presence is not activation. JavaScript-only projects, Fastify v4/other major versions, and framework wrappers that own the HTTP lifecycle (e.g. NestJS adapters) are outside the portable profile unless separately covered by project-specific materials.

## Required skills

- `typescript-core`
- `fastify-expert`

Required base rule: `.agents/rules/typescript_core.md`.

The mutual Fastify rule/skill dependency is intentional. Validate the complete closure with `.agents/rules/material_dependencies.md`; do not activate missing materials silently.

## Source of truth

Before task-specific work, read AGENT_PROJECT.md and inspect relevant package.json, lockfile, resolved Fastify/plugin/Node.js/TypeScript versions, CI, module format, tsconfig, composition root, configuration, routes, hooks, decorators, schemas, tests and validation commands. Fastify v5 requires Node.js 20+ as its original minimum; verify the selected release and dependencies plus supported Node.js lifecycle. Do not equate latest documentation with installed APIs. Preserve the project's runner, schema provider, build, clients and deployment boundaries.

## Constraints

- Author application and framework tests in TypeScript; use native Fastify types, narrow inputs, and type-check independently of successful transpilation/runtime execution. Do not edit generated JavaScript as source.
- Respect plugin encapsulation and registration order. Break encapsulation with fastify-plugin only intentionally; verify decorator dependencies, prefixes, hook scope and sibling visibility. Separate composition from listen; keep transport handlers focused and avoid mandatory layers for trivial code.
- Use one callback or Promise completion model per handler/hook/plugin. Place hooks at the correct lifecycle stage; prevent duplicate replies, shared mutable request/reply state and unintended raw-response bypasses.
- Use trusted application-owned schemas and explicit public HTTP contracts. Validate external input at runtime; inspect coercion, defaults, unknown-field handling and effective compilers. Keep I/O/business checks outside initial schema validation. Use explicit response schemas for applicable public JSON contracts; do not treat serialization as authorization or full validation.
- Map errors to intentional status/headers/body; preserve causes internally without exposing secrets or internal failures. Enforce required authentication/authorization independently of OpenAPI and CORS; identify intentionally public routes, scope privileges, trust proxy only as configured, and preserve protective parser/size limits. Do not introduce identity infrastructure for intentionally public services without a verified requirement.
- Where OpenAPI is selected, keep documentation and real HTTP behavior aligned; register dynamic generation before routes and apply the declared documentation exposure policy.
- Assign ownership, readiness, bounded cancellation and cleanup for clients, pools, timers, subscriptions, streams, sockets and servers. Use Fastify lifecycle hooks appropriately; close owned test instances and verify observable cleanup. A request receive timeout is not a handler deadline.
- Prefer supported public Fastify primitives; do not monkeypatch framework/Node internals or global prototypes. Justify new plugins, caches, monitoring, queue systems, infrastructure and abstractions by verified requirements and authorization. Measure before optimizing; preserve behavior and security.
- Review affected tests with implementation. Prefer inject for application-level HTTP checks and real network tests when transport behavior matters. Use project-declared commands; report unrun checks, missing dependencies and resource cleanup failures.

Use the active skill references for detailed examples and review. Jest, Node.js service E2E, ESLint, Prettier, code-comment quality and other overlays remain optional and independently activated. This rule cannot widen request_routing.md permissions.

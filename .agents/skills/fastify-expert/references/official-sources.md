# Fastify official sources and version evidence

## Authority and use

This profile targets Fastify 5.x with TypeScript on Node.js. The v5 migration guide established Node.js 20+ as its original minimum; that is not a recommendation to deploy an EOL runtime. Check the actual resolved Fastify release, plugin compatibility tables, package engines/peer dependencies, Node.js support schedule, CI and production runtime. Prefer version-specific docs or the matching source tag and shipped declarations over moving latest pages. A lockfile shows resolution, not necessarily the deployed version. Verify installed/runtime evidence when authorized. Never install packages or migrate versions merely to obtain a recommended API.

When sources disagree, prioritize the actual applicable version's supported API, project contract/security policy, and reproducible tests over blog posts, generated snippets or demo conventions. A deprecated or vulnerable deployment is a reported risk, not blanket permission to upgrade. Use the existing documentation workflow, including Context7 only when independently active and authorized.

## Technical principles in practice

Prefer public supported APIs, avoid monkeypatching internals/global prototypes, preserve HTTP/JSON Schema semantics, and minimize overhead without trading away correctness/security or maintainability. Keep plugin ergonomics and compatibility deliberate, and make changes testable. Follow the actual supported release and project style instead of adopting all conventions from framework internals.

## Fastify maintainers' guidance

- [Technical Principles](https://fastify.dev/docs/latest/Reference/Principles/): low overhead, plugin architecture, ergonomics, standards, security and support.
- [Getting Started](https://fastify.dev/docs/latest/Guides/Getting-Started/), [Recommendations](https://fastify.dev/docs/latest/Guides/Recommendations/), [Plugins Guide](https://fastify.dev/docs/latest/Guides/Plugins-Guide/), [How to write a good plugin](https://fastify.dev/docs/latest/Guides/Write-Plugin/).
- [Fastify Style Guide](https://fastify.dev/docs/latest/Guides/Style-Guide/): upstream contribution style, not a mandate to replace a project's TypeScript formatter or conventions.
- [LTS](https://fastify.dev/docs/latest/Reference/LTS/), [V5 Migration Guide](https://fastify.dev/docs/latest/Guides/Migration-Guide-V5/), [releases](https://github.com/fastify/fastify/releases), [security advisories](https://github.com/fastify/fastify/security/advisories), [repository](https://github.com/fastify/fastify).
- [Factory/server](https://fastify.dev/docs/latest/Reference/Server/), [Routes](https://fastify.dev/docs/latest/Reference/Routes/), [Request](https://fastify.dev/docs/latest/Reference/Request/), [Reply](https://fastify.dev/docs/latest/Reference/Reply/), [Errors](https://fastify.dev/docs/latest/Reference/Errors/).
- [Plugins](https://fastify.dev/docs/latest/Reference/Plugins/), [Encapsulation](https://fastify.dev/docs/latest/Reference/Encapsulation/), [Decorators](https://fastify.dev/docs/latest/Reference/Decorators/), [Hooks](https://fastify.dev/docs/latest/Reference/Hooks/), [Lifecycle](https://fastify.dev/docs/latest/Reference/Lifecycle/), [Middleware](https://fastify.dev/docs/latest/Reference/Middleware/).
- [Validation and Serialization](https://fastify.dev/docs/latest/Reference/Validation-and-Serialization/), [Content-Type Parser](https://fastify.dev/docs/latest/Reference/ContentTypeParser/), [Fluent Schema](https://fastify.dev/docs/latest/Guides/Fluent-Schema/), [prototype poisoning](https://fastify.dev/docs/latest/Guides/Prototype-Poisoning/).
- [TypeScript](https://fastify.dev/docs/latest/Reference/TypeScript/), [Type Providers](https://fastify.dev/docs/latest/Reference/Type-Providers/).
- [Logging](https://fastify.dev/docs/latest/Reference/Logging/), [HTTP/2](https://fastify.dev/docs/latest/Reference/HTTP2/), [client abort](https://fastify.dev/docs/latest/Guides/Detecting-When-Clients-Abort/), [Testing](https://fastify.dev/docs/latest/Guides/Testing/), [Benchmarking](https://fastify.dev/docs/latest/Guides/Benchmarking/), [Database](https://fastify.dev/docs/latest/Guides/Database/), [Ecosystem](https://fastify.dev/ecosystem/).
- [Official TypeScript demo](https://github.com/fastify/demo); use for practical comparisons, not mandatory architecture.

## Standards and adjacent authorities

- [Node.js releases](https://nodejs.org/en/about/previous-releases), [TypeScript execution](https://nodejs.org/api/typescript.html), [HTTP](https://nodejs.org/api/http.html), [HTTP/2](https://nodejs.org/api/http2.html), [streams](https://nodejs.org/api/stream.html), [perf_hooks](https://nodejs.org/api/perf_hooks.html), [test runner](https://nodejs.org/api/test.html), [security guidance](https://nodejs.org/en/learn/getting-started/security-best-practices), [event loop and worker pool](https://nodejs.org/en/learn/asynchronous-work/dont-block-the-event-loop).
- [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html), [JSON Schema](https://json-schema.org/), [Ajv options](https://ajv.js.org/options.html), [Ajv data modification](https://ajv.js.org/guide/modifying-data.html), [fast-json-stringify](https://github.com/fastify/fast-json-stringify).
- [HTTP semantics RFC 9110](https://www.rfc-editor.org/rfc/rfc9110), [Problem Details RFC 9457](https://www.rfc-editor.org/rfc/rfc9457), [OpenAPI](https://spec.openapis.org/oas/latest.html), [OWASP API security](https://owasp.org/www-project-api-security/), [OWASP cheat sheets](https://cheatsheetseries.owasp.org/).

Plugin-specific links are in the relevant references. Follow the ecosystem index and the exact installed plugin's README/release notes for supported majors and APIs. Do not equate an organization namespace with a compatibility guarantee.

# Upstream skill and demo assessment

Sources inspected during profile design:

- Matteo Collina's [Fastify best practices skill](https://github.com/mcollina/skills/tree/c75d70dbfbe991d8cec42aeda0b64ff14fbb9ac7/skills/fastify), revision c75d70dbfbe991d8cec42aeda0b64ff14fbb9ac7; [MIT license](https://github.com/mcollina/skills/blob/c75d70dbfbe991d8cec42aeda0b64ff14fbb9ac7/LICENSE).
- [fastify/demo](https://github.com/fastify/demo/tree/895908e4e706b896aa3991f3f6507617edddb1dd), revision 895908e4e706b896aa3991f3f6507617edddb1dd; inspected composition, folder guides, auth hook, Swagger registration, test factory and package metadata.

This is an independently authored profile informed by those sources and official APIs. No upstream skill files, executable scripts or code examples are vendored; preserve MIT notices if substantial upstream material is later copied. The upstream skill is supplementary, not an authority overriding the project profile or request routing.

## Coverage mapping

| Upstream topics | Local references |
| --- | --- |
| plugins, decorators, hooks | architecture-and-plugins; hooks-decorators-and-lifecycle |
| routes | routes-and-http-semantics |
| schemas, serialization | validation-and-serialization; openapi-and-api-contracts |
| typescript | typescript-and-type-providers |
| authentication, cors-security, error-handling | errors-and-security |
| configuration, database | configuration-and-integrations |
| logging | logging-and-observability |
| performance | performance-and-diagnostics |
| content-type, http-proxy, websockets | streaming-websockets-and-proxy |
| deployment | deployment-and-resource-lifecycle |
| testing | testing-and-review |

## Adopt and adapt

- Adopt scoped plugins, startup-time compilation, schema-backed public contracts, native hooks, Pino, injection tests, explicit configuration validation and lifecycle ownership.
- Prefer the existing TypeScript schema strategy; TypeBox is a candidate for new projects, not a mandate. Do not require native type stripping, ESM, a new runner or import.meta.dirname when the runtime/build does not support them.
- Use project-declared configuration sources with startup validation. Environment-only configuration and mandatory env-schema are not universal constraints; validated files, secret stores and injected settings can be legitimate.
- Use distributed rate-limit state only when required by the actual deployment and limit semantics. Redis is one implementation, not a mandatory dependency. Single-process limits can be correct for their declared scope.
- Official DB adapters integrate with lifecycle, but existing drivers/ORMs may be appropriate. Close only owned pools; do not introduce a database layer or new adapter by default.
- Load shedding, worker pools, request coalescing, caching and extra telemetry are options for measured problems; do not prescribe packages without requirements.
- Response schemas are valuable for JSON APIs; streams, buffers, raw or non-JSON responses require their own contract and tests.
- The demo illustrates external plugins before application plugins and routes, feature-based encapsulation, dynamic Swagger before routes, and an inject test factory. Autoload, particular ORM, seed strategy, logging details, authentication exceptions and file layout are examples rather than mandatory or independently security-audited patterns. Prefer explicitly scoped public/authenticated routes over brittle URL-prefix exemptions.

The source review was documentary; examples and all ecosystem package combinations were not executed. Validate the selected project's version and configuration before implementation.

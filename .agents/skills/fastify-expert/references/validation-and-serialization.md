# Validation, schema compilation and serialization

## Runtime contract

Fastify's standard JSON Schema path uses Ajv for validation and fast-json-stringify for schema-backed output. In v5, use full JSON Schema objects for body, params, querystring and response when using the default JSON Schema mechanism; shorthand removed in v5 is not equivalent. Headers have their own contract and actual lowercased names. Do not reject all unrelated HTTP headers accidentally.

Cover required vs absent vs null, numerical ranges/precision, length, array bounds, enums, formats, content types and unknown fields. Verify supported dialect/keywords/formats against the actual validator and serializer; not every JSON Schema keyword is a serialization check. TypeScript interfaces and assertions do not validate network input. Check body content-type selection and parser support, especially non-JSON or custom body content schemas.

## Ajv defaults and mutation

The documented Fastify baseline includes coerceTypes: 'array', useDefaults: true, removeAdditional: true and allErrors: false. Inspect actual options, compiler, per-httpPart behavior and version; these settings can modify the request data. With additionalProperties: false, extra keys can be removed rather than rejected. Defaults apply to missing data per Ajv semantics; test missing, explicit null, coercion and arrays. If the public contract requires rejection rather than removal, configure and test that behavior deliberately, without changing unrelated routes. Avoid allErrors on untrusted inputs without bounding validation cost.

Schemas are trusted code/configuration: compilation generates executable functions. Never compile user-provided schemas. Register stable application schemas with addSchema before dependent routes, choose unique IDs and verify $ref scope (descendants inherit; sibling-local schemas are not generally shared). Custom validators/serializers may need their own schema registry; Fastify addSchema does not automatically configure arbitrary compiler instances. Avoid per-request compilation or mutation of cached schema objects.

Keep database lookups, async authorization and business constraints outside initial validation (preHandler/service). With custom validators use the documented result/error convention, especially with async hooks; attachValidation changes normal rejection behavior and requires explicit handling. Preserve protective parsing against prototype/constructor poisoning.

## Output boundary

Define status/media-type appropriate response schemas for public JSON APIs. Map persistence/domain data to intentional public fields and verify actual serialized output. Additional properties, defaults, required fields and coercion depend on the effective serializer; response schemas are not comprehensive response validation, and raw/pre-serialized/stream/buffer paths may bypass normal object serialization. Do not assume an omitted property is always hidden with custom serializers or additionalProperties enabled. Authorization and tenant filtering happen before producing the representation.

```ts
import type { FastifyPluginAsync } from 'fastify'

interface CreateNoteBody {
  text: string
}

export const notePreview: FastifyPluginAsync = async (app) => {
  app.post<{ Body: CreateNoteBody }>('/preview', {
    schema: {
      body: {
        type: 'object',
        required: ['text'],
        additionalProperties: false,
        properties: { text: { type: 'string', minLength: 1, maxLength: 500 } }
      },
      response: {
        200: {
          type: 'object',
          required: ['length'],
          properties: { length: { type: 'integer', minimum: 0 } }
        }
      }
    }
  }, async (request) => ({ length: request.body.text.length }))
}
```

The example illustrates an explicit body type and schema; under the default Ajv policy extra fields can be stripped and types coerced. It does not claim strict rejection. Test the effective contract with inject and keep types aligned (prefer inference where already supported).

Sources: [Fastify validation/serialization](https://fastify.dev/docs/latest/Reference/Validation-and-Serialization/), [v5 migration](https://fastify.dev/docs/latest/Guides/Migration-Guide-V5/), [Ajv options](https://ajv.js.org/options.html), [Ajv mutations](https://ajv.js.org/guide/modifying-data.html), [fast-json-stringify](https://github.com/fastify/fast-json-stringify).

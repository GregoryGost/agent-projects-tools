---
name: java-data-contracts
description: "Use for Java serialization and validation contracts, Jackson 3 and 2, XML, YAML, JAXB and MapStruct."
---

# Java Data Contracts

Check the Java Data Contracts Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_data_contracts.md + java-data-contracts` pair even with list or stack selection. Apply `java_data_contracts.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Collect representative historical payloads and the expected external contract. Trace reader, writer, codecs, modules and processors.
2. Compare absent, null, empty, unknown and duplicate fields, precision, time zone and type discriminators. Document intentional changes.
3. Test old-to-new and required new-to-old consumption with independent fixtures, including malformed and oversized data.

## Focused references

- [Jackson migration and JSON](references/jackson.md)
- [XML, JAXB and YAML](references/xml-yaml.md)
- [Mapping and validation](references/validation.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Compare the production HTTP mapper with the message serializer on the same record.
- Map an omitted PATCH field and an explicit null. Verify they do not accidentally have identical update semantics.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-gradle`, `java-security`, `spring-boot`, `java-rest-openapi`, `jvm-proguard` only for matching tasks when independently enabled and dependency-valid.

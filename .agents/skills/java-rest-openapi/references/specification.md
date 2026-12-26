# Dialect, springdoc and consumers

Distinguish OAS 3.0 `nullable` from 3.1 JSON Schema null types and distinguish missing from explicit null. Verify discriminators, required fields, read/write direction, parameter encoding, formats and operation IDs with actual tooling. Keep generated output reproducible from its source.

For Boot 4.1.x the springdoc matrix lists 3.1.x through 3.2.x. Confirm the exact patch, Swagger dependencies, Jackson line and MVC versus WebFlux starter. Distinguish API documents from the optional Swagger UI. Check grouped endpoints and proxy base paths. Use an approved diff tool such as oasdiff plus a consumer fixture.

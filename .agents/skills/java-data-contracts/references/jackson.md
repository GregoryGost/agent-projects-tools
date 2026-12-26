# Jackson migration and JSON

Spring Boot 4.1 defaults to Jackson 3. Jackson 2 support is deprecated and intended for migration. Inspect `tools.jackson` versus `com.fasterxml.jackson` artifacts, including modules and builders. Common Jackson annotations retain `com.fasterxml.jackson.annotation`. A Jackson 2 annotation artifact alone does not establish a Jackson 2 mapper.

Check actual auto-configuration and customizers for MVC, WebFlux, client, messaging and persistence. Separate both major versions explicitly where needed. Check builder-based configuration, handling of unknown fields, enum and date formats, decimal precision, record creators and exception types. Keep trusted type IDs allowlisted.

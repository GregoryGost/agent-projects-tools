---
name: java-s3
description: "Use for S3 API and AWS SDK for Java 2.x transfers, multipart, checksums and presigned URLs."
---

# Java S3

Check the Java S3 Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_s3.md + java-s3` pair even with list or stack selection. Apply `java_s3.md` only when independently active. Resolve required materials transitively before use. A detected library grants no activation or installation permission.

## Required Dependencies

- `java-core`
- `.agents/rules/java_core.md`

## Workflow

1. Resolve the AWS SDK 2.x BOM, client type, HTTP implementation, credentials, region and endpoint rules.
2. Select single or multipart transfer based on size, replayability and memory. Define key ownership, preconditions, checksum and cleanup.
3. Exercise partial reads, failed parts, cancellation, lost completion responses and conditional conflicts. Verify stored bytes and owned resource cleanup.

## Focused references

- [SDK and provider contract](references/client.md)
- [Streaming and multipart](references/transfer.md)
- [Sources and version checks](references/official-sources.md)

## Review scenarios when applicable

- Supply a non-repeatable stream and fail mid-transfer. Verify the retry cannot silently send a truncated body.
- Lose a successful completion response. Determine the stored version before retry or cleanup.

Use only relevant, permitted checks. Report the configuration, concrete observed result, consequence and remaining uncertainty.

## Optional coordination

Consult `java-http-client`, `java-resilience`, `java-security`, `java-observability` only for matching tasks when independently enabled and dependency-valid.

# Java S3 rules

Select through `java_s3.md` in Active Rules, `java-s3` in Active Stack Profiles or the enabled profile with the exact pair. Check the Java S3 Profile in `AGENT_PROJECT.md` for scope and versions. Version-specific use requires the declared version and exact `java_s3.md + java-s3` pair even with list or stack selection.

## Required skills

- `java-s3`
- `java-core`
- `.agents/rules/java_core.md`

## Engineering constraints

- Verify endpoint, signing, integrity and conditional semantics against the deployed provider. Keep credentials and presigned URLs out of diagnostics.
- Bound transfer memory, multipart concurrency and retry cost. Ensure retries can recreate the exact content.
- Reconcile unknown completion before repeating a write. Close owned streams and account for incomplete multipart uploads.

Use the project's approved checks within the current request. Report evidence for the affected configuration and mark unavailable required checks NOT VERIFIED.

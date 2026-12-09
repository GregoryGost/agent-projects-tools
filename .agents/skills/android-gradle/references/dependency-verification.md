# Dependency verification

- Read gradle/verification-metadata.xml and selected verification mode; checksums verify known bytes and signatures verify against configured trust. Neither a catalog nor a lockfile supplies that guarantee.

- Do not disable verification, broaden trusted-artifact patterns or accept generated checksums/signatures from the same untrusted download blindly. Investigate coordinate, repository, unexpected artifact and trusted upstream provenance; protect keys/credentials.

- Only regenerate metadata with authorization and independently reviewed provenance, including plugins, metadata and affected configurations where covered. Review exact diff; avoid blind trust-on-first-use.

- Validate strict normal resolution with intended metadata on relevant build/CI tasks; distinguish an offline cache from independent authenticity evidence.

## Primary sources

- https://docs.gradle.org/current/userguide/dependency_verification.html

# Reproducible consumption

Use a disposable file repository and distinct clean consumer builds. Inspect both `.module` selection and POM-based resolution. Verify sources, Javadoc, signatures, checksums and SBOM against the exact transformed artifact when required. Never place signing material in fixtures.

Rebuild with pinned inputs in separate locations. Compare timestamps, file order, manifests, paths, generated metadata and Boot build-info `build.time` if configured. Explain nondeterminism before claiming reproducibility. Do not publish a release as a validation step.

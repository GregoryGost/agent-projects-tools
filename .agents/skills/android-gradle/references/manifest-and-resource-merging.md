# Manifest and resource merging

- Read main/flavor/build-type/library manifests and merger report; inspect final installed/packaged manifest, not just source XML. Check app ID, exported components, permission additions, SDK constraints, provider authorities and placeholders.

- Prefer narrow documented tools:node/replace/remove directives with understood precedence and consequences; don't override library constraints to suppress unexplained errors. Resource collisions and qualifiers require separate inspection.

- Review variant overlays and generated resources, release-only permissions and debug trust config. Do not allow unintended capabilities through transitive manifests.

- Use selected manifest merger output and artifact inspection, test relevant runtime behavior and verify exact variant.

## Primary sources

- https://developer.android.com/build/manage-manifests
- https://developer.android.com/build/build-variants
- https://developer.android.com/guide/topics/resources/providing-resources

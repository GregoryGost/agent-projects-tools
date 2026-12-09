# Variants and source sets

- Map module build types, flavor dimensions, applicationId/namespace, source set overlays, test variants and matching fallbacks. ApplicationId identifies installed app; namespace controls generated code; do not conflate them.

- Use public AndroidComponents/Variant API with beforeVariants/onVariants when supported; avoid deprecated internal variant APIs, task-name heuristics and afterEvaluate. Understand lazy wiring and actual source precedence.

- Keep environment endpoints/secrets and signing boundaries explicit; do not accidentally ship debug resources or enable debuggable in production. No broad variant proliferation by default.

- Inspect merged manifests/resources and effective dependencies for every required variant, not just debug; test missing variant matching and release behavior.

## Primary sources

- https://developer.android.com/build/build-variants
- https://developer.android.com/build/extend-agp

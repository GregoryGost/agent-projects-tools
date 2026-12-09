# Build performance and caching

- Measure configuration and task execution separately with approved build scans/profiling or local tooling; do not upload build data to external services without consent. Identify nonincremental tasks, unnecessary variants and cache misses.

- Distinguish configuration cache from build cache and incremental execution. Declare task inputs/outputs and avoid global/environment-dependent hidden reads; inspect incompatible plugins and tasks before enabling caches.

- Prefer normal incremental builds; clean is not routine troubleshooting and can destroy useful evidence. Keep cache isolation and reproducibility; no global cache deletion or daemon shutdown affecting unrelated builds.

- Compare representative warm/cold builds under the same conditions; no performance claim from one run.

## Primary sources

- https://docs.gradle.org/current/userguide/configuration_cache.html
- https://docs.gradle.org/current/userguide/build_cache.html
- https://developer.android.com/build/optimize-your-build

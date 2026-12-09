# Hilt and dependency injection

- Use the existing DI strategy. For Hilt verify application entrypoint, Android entrypoints, component hierarchy and actual Hilt/Dagger/plugin/KSP or kapt versions. Do not add a framework merely for a small construction graph.

- Scope bindings only when sharing or costly initialization requires it; a SingletonComponent is process-scoped. Avoid passing activity dependencies into longer-lived components. Qualify multiple bindings explicitly; prefer constructor injection when the type is owned.

- Separate construction and resource shutdown: DI scope does not automatically close arbitrary resources. Use application context only where appropriate; assisted/runtime values must have explicit owners.

- Check graph compilation, variant-specific replacements and lifecycle tests; use selected Hilt testing facilities for actual integration instead of production singleton mutation.

## Primary sources

- https://developer.android.com/training/dependency-injection/hilt-android
- https://developer.android.com/training/dependency-injection/hilt-android#component-scopes
- https://developer.android.com/training/dependency-injection/hilt-testing

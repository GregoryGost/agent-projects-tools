# Typed configuration

Register `@ConfigurationProperties` through the intended scan or explicit enablement. Prefer cohesive immutable value types where suitable. Bind durations and data sizes with explicit units. Use `@Validated` and cascading validation for nested values. Separate missing, empty and invalid inputs and check defaults.

Trace Config Data imports, profile-specific files, environment, system properties, command-line and test overrides using actual property sources. Test relaxed binding, list replacement versus map merging and configuration errors. Redact origin details when sensitive. Avoid returning secret-bearing records in diagnostics.

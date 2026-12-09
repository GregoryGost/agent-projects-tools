# Material 3 and Expressive

- Determine whether the project uses Material 2, Material 3, Views Material Components or a custom system; inspect resolved dependencies and the design contract before selecting components.
- Use semantic color roles, typography, shapes and motion consistently. Select components for their interaction semantics, not appearance alone; use expressive variants only when they improve task hierarchy or feedback.
- Material 3 Expressive extends available design choices; verify the exact component, API stability, artifact version and support before use. Do not assume every Expressive feature exists in the project's version or require a migration.
- Keep dynamic color optional according to the existing policy; test the fallback and actual semantic contrast. Preserve recognizable status/error colors while providing non-color meaning.
- Prefer built-in behavior where it meets the contract; custom replacements require equivalent input, accessibility and lifecycle evidence.

## Primary sources and applicability

- https://m3.material.io/
- https://developer.android.com/develop/ui/compose/designsystems/material3
- https://developer.android.com/jetpack/androidx/releases/compose-material3

Use the applicable source section and actual project/OS/library contract; these are synthesized review defaults, not copied specifications. See [source policy](official-sources.md).

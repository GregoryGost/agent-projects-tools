# Reflection and annotations

Trace each reflective access to the exact class, constructor, field or method and the caller's name or annotation lookup. Preserve runtime annotations, defaults, parameter annotations, generic `Signature`, nesting and parameter names when consumed. Preserve `Record` and sealed-type metadata where required.

`-keepattributes` alone cannot keep an otherwise removed target. Check `-parameters` at compilation when relying on names. Test the actual reflective call after optimization and renaming.

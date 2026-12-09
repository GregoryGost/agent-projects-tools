# R8 and resource shrinking

- Inspect effective release minification/resource shrinking and merged consumer rules. Prefer precise keep rules for real reflection/JNI/serialization contracts; avoid global -keep, -dontwarn or disabling optimization to mask failures.

- Preserve native method/class names and signatures when lookup depends on names; account for RegisterNatives, callbacks and generated serializers. Use version-specific AGP/R8 behavior.

- Protect and retain mapping/symbol artifacts by release identity; retrace stack traces against matching mapping. Verify removed resources and dynamically referenced resources where applicable.

- Test minified release equivalent with actual startup and affected features; debug success is insufficient.

## Primary sources

- https://developer.android.com/topic/performance/app-optimization/enable-app-optimization
- https://developer.android.com/topic/performance/app-optimization/add-keep-rules
- https://developer.android.com/tools/retrace

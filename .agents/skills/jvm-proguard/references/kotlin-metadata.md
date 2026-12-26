# Kotlin consumers

Identify Kotlin reflection, default arguments, named parameters, suspend signatures, inline functions, serializers and module metadata used downstream. Check support for the selected Kotlin metadata version and the engine's documented `kotlin.Metadata` retention rules.

Keeping the metadata annotation cannot restore removed declarations. Compile a Kotlin consumer and test reflective lookup with the transformed library. Do not assume Android R8 options transfer unchanged.

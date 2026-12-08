# JVM and Java interoperability

Only use in JVM/Android source sets. Inspect Java signatures and nullability annotations, compiler annotation policy, generics and actual runtime contracts. Platform types may bypass compile-time null checks; normalize at boundaries and test null from Java. Java collection mutation/element nullability may violate Kotlin expectations. Beware primitive boxing, array covariance, SAM callbacks, checked exceptions, synchronized blocking and thread affinity. Java getter syntax in Kotlin does not establish cheap/pure access.

When publishing Kotlin to Java inspect generated signatures, defaults/overloads, companion/static access, properties, value classes, suspend continuations and checked exception declarations. @JvmOverloads, @JvmStatic, @JvmName and @Throws are intentional ABI choices, not automatic decorations. Verify existing Java callers and binary consumers; no cosmetic changes to JVM signatures. Kotlin suspend is not a Java CompletableFuture; use an existing compatible adapter only if the project requires one. For Android distinguish JVM target from Android runtime/API availability and desugaring; Android lifecycle/SDK rules are not inferred by this skill.

Sources: https://kotlinlang.org/docs/java-interop.html ; https://kotlinlang.org/docs/java-to-kotlin-interop.html ; https://kotlinlang.org/docs/inline-classes.html

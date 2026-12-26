# Compilation and runtime matrix

Spring Boot 4.1 supports Gradle 8.x from 8.14 and 9.x. Running Gradle itself on Java 25 also needs Gradle 9.1.0 or later. Check the exact release and plugin intersection before adoption. Keep the Boot plugin on intended application modules and avoid repackaging shared libraries.

In a Java-plugin Groovy build a 25 compiler can be selected with `java { toolchain { languageVersion = JavaLanguageVersion.of(25) } }`. For source sets targeting 21 set `options.release = 21` on their `JavaCompile` tasks. Select the corresponding `Test.javaLauncher` explicitly for each supported test JVM, wire classpath and test classes for custom tasks and use `useJUnitPlatform()` for Jupiter. Check `outgoingVariants` and actual consumers.

# Release and consumer matrix

For one Java 21 artifact built with javac 25 use `--release 21` to constrain language, class format and documented platform APIs. Source and target alone can leak newer APIs. Check processors, enhancement, generated classes and multi-release entries selected by each JVM. Base classes for Java 21 must be readable as major 65 or earlier. Java 25 uses major 69.

Check transitive runtime dependencies separately. Verify Gradle variant `org.gradle.jvm.version`, actual POM consumers and the launch image. A modern compiler cannot validate the runtime of every dependency. Keep a separate 25-only module, variant or a carefully tested multi-release JAR only when required.

# Components and dependency exposure

For a Java library use the consumable Java component and inspect `api` versus `implementation`, compile-only API requirements and runtime-only drivers. A Boot executable with nested libraries is unsuitable as an ordinary classpath dependency. Ensure a classifier does not accidentally select that file.

Use `java-platform` and its platform component for BOM constraints. Inspect dependency management, any imported BOMs and published version mapping. A catalog of aliases is distinct from a published platform. Gradle capabilities, rich constraints and variants may lose information in a Maven POM.
